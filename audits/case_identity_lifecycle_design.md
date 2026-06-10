# Diseño robusto identidad cliente/caso PesasChile AI

## 1. Problema actual

El error `Duplicate entry '56941386038|organic_whatsapp|open' for key 'uq_active_case_key'` no es un problema aislado de concurrencia. Expone una debilidad estructural:

- `OPS_Handoff_Manager` busca caso existente principalmente por `wa_id`.
- Si no encuentra uno, crea `active_case_key = wa_id|service_code|open`.
- `OPS_Case_Closer` cierra por `status = 'closed'`, pero no redefine la identidad activa.
- `WA_01_Context_Resolver` y `OPS_Response_Executor_SendWhatsApp` siguen usando `wa_id` como pivote principal para recuperar o actualizar casos.

Consecuencia:

- distintos casos del mismo cliente dentro del mismo servicio colisionan
- un caso cerrado puede seguir bloqueando la creación lógica de otro
- un update puede caer sobre el caso equivocado
- los mensajes se agrupan por teléfono y no por caso real

Evidencia local:

- `WA_01_Context_Resolver -> MySQL - Get Active Case`: lookup por `wa_id`
- `OPS_Handoff_Manager -> MySQL - Get Existing Active Case`: lookup por `wa_id`
- `OPS_Handoff_Manager -> Code - Prepare Create Case Query`: `active_case_key = ${waId}|${serviceCode}|open`
- `OPS_Response_Executor_SendWhatsApp -> Code - Prepare Update Case Query`: update por `wa_id`
- `OPS_Case_Closer -> Code - Prepare Case Close`: cierra por `case_id`, `active_case_key` o combinaciones alternativas, pero el modelo de identidad sigue débil
- `hub-case-reopen`: reapertura operacional vía template, pero sin modelo explícito de `reopened_at` ni nueva identidad de hilo

## 2. Por qué ON DUPLICATE KEY UPDATE no basta

`ON DUPLICATE KEY UPDATE` puede servir como defensa secundaria contra carrera entre dos ejecuciones simultáneas, pero no resuelve la regla de negocio.

No basta porque:

- no decide si el evento debe reusar un caso existente, reabrir uno cerrado o crear uno nuevo
- puede mezclar casos distintos del mismo cliente bajo una llave demasiado gruesa
- oculta errores de resolución de identidad en vez de corregirlos
- no separa `customer identity`, `case scope`, `conversation thread` y `lifecycle`
- no resuelve el choque entre casos cerrados y casos nuevos con la misma semántica operacional

Regla: primero se resuelve identidad fuerte; después, si dos workers intentan crear exactamente el mismo scope activo al mismo tiempo, el upsert o el retry puede actuar como defensa técnica.

## 3. Modelo conceptual propuesto

Separar explícitamente cinco capas:

1. `customer identity`
   - quién es el cliente, estable a través del tiempo
   - no depende del caso actual

2. `case identity`
   - la fila única del caso
   - mantener `conversation_case_id` como identidad primaria inmutable del caso

3. `conversation thread`
   - el hilo conversacional operativo
   - permite distinguir un WhatsApp orgánico de hoy respecto de otro de la próxima semana

4. `source linkage`
   - referencia al origen operacional real
   - `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`

5. `lifecycle status`
   - estado operativo del caso
   - separado del tema, del cliente y del hilo

Identidades propuestas:

- `customer_key`: identidad estable del cliente
- `case_scope_key`: identidad del alcance del caso activo
- `case_thread_key`: identidad del hilo conversacional dentro del scope
- `conversation_case_id`: identidad interna de la fila del caso

## 4. Campos nuevos propuestos

Nuevos campos en `n8n_conversation_cases`:

- `customer_key` nullable inicialmente
- `case_scope_key` nullable inicialmente
- `case_thread_key` nullable inicialmente
- `case_topic` nullable inicialmente
- `lifecycle_status` nullable inicialmente
- `opened_at` nullable inicialmente
- `closed_at` ya existe en parte del modelo; normalizar uso
- `reopened_at` nullable
- `last_reopened_from_case_id` nullable
- `active_scope_key` nullable

Nuevos campos recomendados en `n8n_conversation_messages`:

- `customer_key`
- `case_scope_key`
- `case_thread_key`
- `case_topic`

Semántica:

- `conversation_case_id`: PK del caso
- `customer_key`: identidad del cliente
- `case_scope_key`: determina si dos eventos pertenecen al mismo caso operativo
- `case_thread_key`: determina si dos mensajes pertenecen al mismo hilo temporal dentro del scope
- `active_scope_key`: copia de `case_scope_key` solo cuando el caso está activo; `NULL` cuando está cerrado/archivado

`active_scope_key` existe para permitir unicidad futura sin bloquear históricos cerrados.

## 5. Reglas de customer_key

Prioridad recomendada:

1. `id_customer`
2. `wa_id` normalizado
3. `email` normalizado
4. `phone_normalized`

Formato recomendado:

- `prestashop:{id_customer}`
- `wa:{phone_normalized}`
- `email:{lower(trim(email))}`
- `phone:{phone_normalized}`

Reglas:

- siempre normalizar teléfono a formato canónico Chile antes de construir clave
- si existe `id_customer`, esa debe dominar sobre teléfono o email
- `wa_id` y `phone_normalized` no deben convivir como dos identidades distintas si representan el mismo número
- `customer_key` debe ser persistido tanto en caso como en mensaje para trazabilidad completa

## 6. Reglas de case_scope_key

`case_scope_key` debe representar el alcance operativo del caso, no solo el cliente ni solo el servicio.

Componentes candidatos, en orden de relevancia:

- `customer_key`
- `service_code`
- `case_origin_type`
- `source_table`
- `source_id`
- `id_order`
- `case_topic`
- `thread bucket` si es orgánico

Reglas por escenario:

1. Casos con cola operacional explícita
   - usar `source_table + source_id` como pivote principal
   - ejemplo:
   - `prestashop:108299|postventa_armado|queue|n8n_postventa_queue|418065|78047`

2. Casos ligados a mantención
   - ejemplo:
   - `prestashop:108299|postventa_mantencion|queue|n8n_mantenciones_cardio_queue|12345|78047`

3. Casos ligados a orden sin `source_id`
   - ejemplo:
   - `prestashop:108299|ventas_whatsapp|order|78047|cotizacion`

4. WhatsApp orgánico sin orden ni source
   - usar `customer_key + service_code + case_topic + thread bucket`
   - ejemplo:
   - `wa:56941386038|organic_whatsapp|consulta_general|thread:20260609`

Reglas adicionales:

- `case_topic` no debe ser texto libre crudo del LLM; debe mapear a una taxonomía acotada
- si existe `source_table + source_id`, eso pesa más que `case_topic`
- si existe `id_order`, debe formar parte del scope para evitar mezclar pedidos distintos
- `case_scope_key` no debe incluir `open` como sufijo semántico

## 7. Reglas de resolución de caso

Resolución obligatoria antes de crear caso:

1. `conversation_case_id` / `case_id` explícito
2. `source_table + source_id` activo
3. `id_order + service_code` activo
4. `case_scope_key` activo
5. `customer_key + service_code + case_topic + ventana temporal`
6. si no hay match, crear caso nuevo

Nunca usar `wa_id` solo como criterio suficiente para crear, actualizar o cerrar.

Reglas prácticas:

- si llega `conversation_case_id`, ese gana
- si el mensaje es respuesta a un outbound con `conversation_case_id`, reusar ese caso
- si el caso está `closed` pero el mismo `case_scope_key` reaparece dentro de una ventana de reapertura válida, se decide si reabrir o crear nuevo según política
- si el caso está `closed` y reaparece fuera de ventana, crear caso nuevo y registrar relación con el anterior si aplica

Ventanas sugeridas:

- `queue/source-linked`: reusar mientras el origen siga activo
- `order-linked`: reusar mientras el pedido siga en gestión
- `organic_whatsapp`: reusar por `case_topic` dentro de ventana de 24 a 72 horas; fuera de eso, nuevo hilo/caso

## 8. Ciclo de vida de casos

Estados propuestos:

- `active`
- `waiting_customer`
- `waiting_human`
- `closed`
- `archived`

Mapeo sugerido desde estados actuales:

- `new` -> `active`
- `open` -> `active`
- `pending` -> `waiting_customer`
- `waiting_customer` -> `waiting_customer`
- `human_required` -> `waiting_human`
- `waiting_human` -> `waiting_human`
- `closed` -> `closed`
- `resolved` / `resuelto` -> `closed`
- `archived` -> `archived`

Eventos de transición:

- `opened_at`: creación del caso
- `closed_at`: cierre operativo
- `reopened_at`: cuando un caso cerrado vuelve a estado activo o de espera

Regla de reapertura:

- no toda nueva interacción sobre el mismo cliente debe reabrir el mismo caso
- reabrir solo si coincide el `case_scope_key` y la política temporal/operacional lo permite
- si no coincide el scope, crear caso nuevo aunque sea el mismo cliente

## 9. Migración DB por fases

### Fase A

Agregar columnas nuevas nullable y crear índices no únicos.

SQL conceptual:

```sql
ALTER TABLE n8n_conversation_cases
  ADD COLUMN customer_key VARCHAR(255) NULL,
  ADD COLUMN case_scope_key VARCHAR(512) NULL,
  ADD COLUMN case_thread_key VARCHAR(255) NULL,
  ADD COLUMN case_topic VARCHAR(120) NULL,
  ADD COLUMN lifecycle_status VARCHAR(40) NULL,
  ADD COLUMN opened_at DATETIME NULL,
  ADD COLUMN reopened_at DATETIME NULL,
  ADD COLUMN last_reopened_from_case_id BIGINT NULL,
  ADD COLUMN active_scope_key VARCHAR(512) NULL;

CREATE INDEX idx_cases_customer_key ON n8n_conversation_cases (customer_key);
CREATE INDEX idx_cases_scope_key ON n8n_conversation_cases (case_scope_key);
CREATE INDEX idx_cases_thread_key ON n8n_conversation_cases (case_thread_key);
CREATE INDEX idx_cases_lifecycle_status ON n8n_conversation_cases (lifecycle_status);
CREATE INDEX idx_cases_source_active ON n8n_conversation_cases (source_table, source_id, lifecycle_status);
CREATE INDEX idx_cases_order_service_active ON n8n_conversation_cases (id_order, service_code, lifecycle_status);
```

Backfill inicial:

- `customer_key` desde `id_customer`, luego `wa_id`
- `case_topic` desde `last_intent` / `first_intent`
- `lifecycle_status` desde `status`
- `opened_at` desde `first_message_at` o `created_at`
- `active_scope_key = NULL` para cerrados/archivados; para activos, copiar `case_scope_key` cuando ya exista

### Fase B

Modificar `OPS_Handoff_Manager`:

- construir `customer_key`
- construir `case_scope_key`
- resolver por identidad fuerte antes de crear
- ajustar `MySQL - Get Existing Active Case`
- ajustar `Code - Prepare Create Case Query`
- ajustar `MySQL - Get Final Case`

### Fase C

Modificar:

- `WA_01_Context_Resolver`
- `OPS_Response_Executor_SendWhatsApp`
- `OPS_Case_Closer`
- flujos HUB de reply/reopen/close

Objetivo:

- recuperar mensajes y casos por identidad fuerte
- linkear siempre `conversation_case_id`
- cerrar y reabrir según `lifecycle_status`

### Fase D

Evaluar unicidad robusta nueva.

SQL conceptual:

```sql
CREATE UNIQUE INDEX uq_cases_active_scope_key
  ON n8n_conversation_cases (active_scope_key);
```

Regla operacional:

- `active_scope_key = case_scope_key` cuando `lifecycle_status IN ('active', 'waiting_customer', 'waiting_human')`
- `active_scope_key = NULL` cuando `lifecycle_status IN ('closed', 'archived')`

Eso permite múltiples históricos cerrados con el mismo `case_scope_key` y solo un activo por scope.

## 10. Cambios por workflow

### WA_00_Webhook_Master

- mantener insert inbound
- empezar a propagar `customer_key` y cualquier `conversation_case_id` conocido si llega desde contexto futuro
- no resolver caso aquí; solo transportar mejor identidad

### WA_01_Context_Resolver

- reemplazar lookup principal por `wa_id` por resolución jerárquica
- `Get Active Case` debe priorizar `conversation_case_id`, `source_*`, `id_order + service_code`, `case_scope_key`
- `Get Recent Messages` debe preferir `conversation_case_id` o `case_thread_key` cuando existan

### OPS_Handoff_Manager

- dejar de construir `active_case_key = wa_id|service_code|open`
- crear `customer_key`, `case_scope_key`, `case_thread_key`, `case_topic`, `lifecycle_status`
- resolver caso antes de crear
- si se decide reapertura, registrar `reopened_at`
- `Get Existing Active Case` no debe usar `wa_id` como lookup central

### OPS_Response_Executor_SendWhatsApp

- dejar de actualizar caso por `wa_id`
- usar `conversation_case_id`, luego `case_scope_key`, luego combinaciones fuertes
- insertar siempre `conversation_case_id` en outbound
- persistir también `customer_key`, `case_scope_key` y `case_thread_key` cuando existan

### OPS_Case_Closer

- cerrar por `conversation_case_id` o identidad fuerte
- mover de `status` a `lifecycle_status`
- al cerrar:
  - `lifecycle_status = 'closed'`
  - `closed_at = now()`
  - `active_scope_key = NULL`
- mantener link de mensaje inbound a `conversation_case_id`

### hub-case-reply

- hoy responde por `case_view_token` y actualiza `status`
- debe actualizar `lifecycle_status`
- outbound manual debe guardar `conversation_case_id`, `customer_key`, `case_scope_key`, `case_thread_key`

### hub-case-reopen

- hoy envía template y mueve `status` a `pending`
- debe distinguir entre:
  - reapertura del mismo caso
  - continuación del mismo scope con hilo nuevo
- debe persistir `reopened_at` cuando la política determine reapertura real

### hub-case-close

- mantener cierre por `case_view_token`
- al cerrar, liberar `active_scope_key`
- usar mapeo consistente de `close_reason` a `lifecycle_status = 'closed'`

## 11. Riesgos

- `case_topic` mal normalizado puede fragmentar scopes o mezclar temas
- `customer_key` basado en `wa_id` seguirá siendo imperfecto hasta tener customer master fuerte
- una migración parcial puede dejar workflows mixtos usando dos modelos a la vez
- si `source_table/source_id` trae datos anómalos, la identidad fuerte puede seguir resolviendo mal
- la vista `n8n_vw_hub_cases` deberá alinearse con el nuevo lifecycle
- si no se backfillea bien el histórico, el HUB mostrará casos con identidad incompleta

## 12. Plan de implementación incremental

1. Agregar columnas nuevas y backfill básico
2. Instrumentar generación de `customer_key` y `case_scope_key` sin cambiar todavía el comportamiento final
3. Cambiar `OPS_Handoff_Manager` para resolver antes de crear
4. Cambiar `WA_01_Context_Resolver` para leer por identidad fuerte
5. Cambiar sender para actualizar por `conversation_case_id` / `case_scope_key`
6. Cambiar closer y HUB para lifecycle nuevo
7. Recién después, introducir unicidad en `active_scope_key`

## 13. Qué mantener como fallback temporal

Durante transición conviene mantener:

- `conversation_case_id` como PK actual
- `status` además de `lifecycle_status`, hasta que todo el ecosistema lea el nuevo campo
- `active_case_key` como alias legado solo de compatibilidad, no como fuente de verdad
- `case_view_token` como acceso HUB
- `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`

Fallback temporal de resolución:

- si no existe `case_scope_key`, usar combinaciones fuertes actuales:
  - `case_id`
  - `active_case_key`
  - `source_table + source_id`
  - `wa_id + id_order`
- `wa_id` solo puede quedar como último recurso de lectura diagnóstica, no como criterio suficiente de update/create/close

## 14. Casos de prueba

1. Cliente con dos casos abiertos del mismo teléfono:
   - armado y mantención simultáneos
   - no deben colisionar

2. Cliente con mismo `wa_id` y dos pedidos distintos:
   - casos separados por `id_order`

3. Caso orgánico de hoy y otro orgánico una semana después:
   - mismo `customer_key`
   - distinto `case_thread_key`
   - nuevo caso si no aplica reapertura

4. Caso cerrado por rechazo y nueva conversación sobre otro tema:
   - no reabrir caso anterior
   - crear nuevo scope

5. Caso cerrado y nueva interacción sobre mismo `source_table + source_id` dentro de ventana válida:
   - reapertura controlada o continuidad del mismo scope

6. Reply manual desde HUB:
   - outbound queda con `conversation_case_id`
   - se mantiene `customer_key` y `case_scope_key`

7. Reopen desde HUB con ventana WhatsApp cerrada:
   - template enviada
   - caso pasa a estado coherente de espera de cliente
   - `reopened_at` se actualiza solo si la política lo define

8. Sender automático después de Policy:
   - update del caso por `conversation_case_id` o `case_scope_key`
   - nunca por `wa_id` solamente

9. Closer sin `source_table`:
   - cierre válido del caso
   - `active_scope_key = NULL`

10. Concurrencia:
   - dos ejecuciones intentando crear el mismo scope activo
   - una crea, la otra reintenta resolución y reusa el caso
   - el control técnico puede usar defensa secundaria, pero la regla de negocio ya debe haber resuelto identidad fuerte
