# Auditoría flujo conversacional PesasChile AI

## 1. Resumen ejecutivo

Alcance revisado:

- Workflows revisados: 11/11
- Workflows faltantes: ninguno
- Nodos analizados: 166
- Evidencia base usada: `data/workflows/*.json` prioritarios y `audits/field_usage_report.md`

Distribución de riesgos:

- P0: 4
- P1: 4
- P2: 4
- P3: 2

Conclusión operacional directa:

El flujo conversacional está bien encaminado en su separación por etapas, pero hoy tiene cuatro riesgos estructurales que afectan trazabilidad y seguridad operativa: el envío outbound no preserva `conversation_case_id` en el insert de mensajes, el update de casos después del envío depende solo de `wa_id`, el cierre de casos puede reportar falso negativo cuando no hay `source_table` operativa y la ruta de Meta está fija a un `phone_number_id` hardcodeado. Eso significa que el sistema puede enviar correctamente y aun así perder relación con el caso, actualizar el caso incorrecto o marcar cierres como fallidos.

## 2. Mapa de flujo actual

- `WA_00_Webhook_Master`
  - Nodo clave: `Code - Parse Meta Payload`
  - Destino: normalización inbound
  - Payload: evento Meta crudo
  - Campos preservados: `wa_id`, `phone_number_id`, `contact_name`, `provider_message_id`, `message_text`
  - Riesgo: el payload útil se reduce antes de ir a contexto

- `WA_00_Webhook_Master`
  - Nodo clave: `Code - Build Context Resolver Input`
  - Destino: `Call 'WA_01_Context_Resolver'`
  - Payload: `input_event` resumido + `raw`
  - Campos preservados: `wa_id`, `phone_normalized`, `message_text`, `provider_message_id`, `phone_number_id`, `contact_name`
  - Campos potencialmente perdidos: `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`, `conversation_case_id`

- `WA_01_Context_Resolver`
  - Nodo clave: `Code - Build Context Output`
  - Destino: `Call 'AI Orchestrator - Router Master2️⃣'`
  - Payload: contexto enriquecido
  - Campos preservados: `active_case_key`, `service_code`, `department`, `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`, `conversation_case_id`, `manual_reply`, `blocked`
  - Riesgo: el caso activo se resuelve principalmente por `wa_id`

- `AI Orchestrator - Router Master2️⃣`
  - Nodo clave: `Code - Return Orchestrator Result`
  - Destino: `Switch - Target Agent`
  - Payload: `classification`, `decision`, `case_update`, `switch_action`, `input_event`, `service_context`
  - Campos preservados: `final_action`, `close_reason`, `suppress_mail`, `source_*`, `id_*`, `invoice_number`
  - Campos potencialmente ambiguos: mensajes cortos tipo `sí`, `ok`, `me interesa`, `cuánto sale`

- `Switch - Target Agent`
  - Rutas:
    - `AI_AGENT_Postventa`
    - `AI_AGENT_Sales`
    - `AI_AGENT_SAC`
    - `OPS_Handoff_Manager`
    - `OPS Case Closer`
    - `Response_Executor`
  - Riesgo: la decisión real queda repartida entre `classification.target_agent`, `decision.action_type` y `switch_action`

- `AI_AGENT_Postventa`
  - Nodo clave: `Code - Return Agent Result`
  - Destino: `OPS_Handoff_Manager`
  - Payload: handoff forzado
  - Campos preservados: `service_code`, `department`, `source_*`, `id_*`, `invoice_number`, `message_text`
  - Campos potencialmente perdidos: no genera `response_text` utilizable para envío automático

- `AI_AGENT_Sales`
  - Nodo clave: `Code - Return Agent Result`
  - Destino: `OPS_Response_Executor` o handoff posterior
  - Payload: respuesta comercial o tool request
  - Campos preservados: `wa_id`, `phone_number_id`, `case_update`, `service_context`
  - Riesgo: reglas de continuidad postventa son mucho menos explícitas que en Router/Postventa

- `AI_AGENT_SAC`
  - Nodo clave: `Code - Return Agent Result`
  - Destino: `OPS_Handoff_Manager`
  - Payload: bloqueo de autonomía
  - Campos preservados: `requires_human`, `blocked`, `service_code`, `department`
  - Riesgo: puede arrastrar `message.text` aunque la conversación deba quedar bloqueada para envío

- `OPS_Handoff_Manager`
  - Nodo clave: `Code - Return Handoff Result`
  - Destino: `AI_AGENT_ResponsePolicy`
  - Payload: `response_policy_input`
  - Campos preservados: `final_case`, `handoff_context`, `case_update`, `input_event`
  - Campos potencialmente ambiguos: lookup de caso existente por `wa_id`, `active_case_key` demasiado grueso

- `AI_AGENT_ResponsePolicy`
  - Nodo clave: `Code - Build ResponsePolicy Result`
  - Destino: `IF - ResponsePolicy Allows Reply`
  - Payload: `send_request`, `response_policy_result`
  - Campos preservados: `recipient_phone`, `phone_number_id`, `allowed_to_send`, `manual_reply` auditado
  - Riesgo: `route_hint = reroute_required` no mueve el flujo; queda como dato informativo

- `OPS_Response_Executor`
  - Nodo clave: `Code - Validate Auto Reply Rules`
  - Destino: `OPS_Response_Executor_SendWhatsApp`
  - Payload: `send_request`
  - Campos preservados: `recipient_phone`, `phone_number_id`, `text`, `allowed_to_send`, `blocked`
  - Campos potencialmente perdidos: `manual_reply`, `suppress_auto_reply`, `whatsapp_window_open`

- `OPS_Response_Executor_SendWhatsApp`
  - Nodo clave: `Code - Build Meta WhatsApp Payload`
  - Destino: HTTP Meta + MySQL outbound + update case
  - Payload: `meta_payload`, `outbound_context`
  - Campos preservados: `recipient_phone`, `phone_number_id`, `service_code`, `source_*`, `id_*`
  - Campos perdidos: `conversation_case_id` no se inserta en `n8n_conversation_messages`

- `OPS_Case_Closer`
  - Nodo clave: `Code - Prepare Case Close`
  - Destino: updates de caso, cola fuente y link inbound
  - Payload: queries SQL preparadas
  - Campos preservados: `close_reason`, `final_action`, `active_case_key`, `source_*`, `id_*`
  - Riesgo: el resultado final `ok` puede quedar en falso cuando la rama correcta era “no source update needed”

## 3. Matriz por workflow y nodo

| workflow | nodo | tipo | función probable | campos de entrada esperados | campos de salida producidos | campos críticos ausentes | riesgo operativo | recomendación |
|---|---|---|---|---|---|---|---|---|
| WA_00_Webhook_Master | Code - Parse Meta Payload | code | Parsear webhook Meta | payload crudo | evento normalizado inicial | `conversation_case_id`, `source_*` | Bajo | Mantener |
| WA_00_Webhook_Master | Code - Prepare Insert Inbound | code | Preparar persistencia inbound | `wa_id`, `phone_number_id`, `message_text` | query insert inbound | `active_case_key` | Bajo | Mantener |
| WA_00_Webhook_Master | Code - Build Context Resolver Input | code | Armar input mínimo para resolver contexto | inbound canonizado | `input_event`, `raw` | `source_*`, `id_*`, `conversation_case_id` | Medio | Pasar más identificadores si ya existen |
| WA_00_Webhook_Master | Code - Normalize Action For Switch | code | Alinear decisión para switch | outputs de agentes/policy | `switch_action` | `manual_reply`, `whatsapp_window_open` | Medio | No duplicar reglas de policy en dos lugares |
| WA_00_Webhook_Master | Code - Agent Dispatcher | code | Evitar loops de redispatch | `switch_action`, target agent | nuevo destino o handoff | n/a | Medio | Mantener guardrail y documentarlo |
| WA_01_Context_Resolver | Code - Normalize Resolver Input | code | Normalizar entrada de resolver | input_event + raw | input estándar | n/a | Bajo | Mantener |
| WA_01_Context_Resolver | MySQL - Get Active Case | mySql | Buscar caso abierto | `wa_id` | caso activo | `source_table`, `source_id` en WHERE | Alto | Resolver caso por `case_id`/`active_case_key`/`source_*` cuando existan |
| WA_01_Context_Resolver | MySQL - Get Recent Messages | mySql | Traer historial | `wa_id` | mensajes recientes | filtro por caso | Alto | Priorizar `conversation_case_id` si existe |
| WA_01_Context_Resolver | MySQL - Get Recent Cases | mySql | Traer casos recientes | `wa_id` | casos recientes | criterio de servicio robusto | Medio | Incluir `service_code` al desambiguar |
| WA_01_Context_Resolver | Code - Build Context Output | code | Construir contexto final | datasets SQL | `service_context`, `case_context`, `conversation_context`, flags | n/a | Medio | Mantener, pero endurecer identidad de caso |
| AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | code | Preparar input del router | contexto completo | input normalizado | n/a | Bajo | Mantener |
| AI Orchestrator - Router Master2️⃣ | Code - Build DeepSeek Payload | code | Definir prompt del router | contexto normalizado | payload modelo | n/a | Medio | Reducir contradicciones con Postventa |
| AI Orchestrator - Router Master2️⃣ | Code - Validate Output | code | Validar JSON del modelo | output LLM | output saneado | n/a | Bajo | Mantener |
| AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | code | Devolver decisión operativa | output validado + contexto | `classification`, `case_update`, `switch_action` | n/a | Alto | Centralizar semántica de cierre/reroute |
| AI_AGENT_Postventa | Code - Build DeepSeek Payload | code | Forzar handoff postventa | contexto postventa | prompt LLM | n/a | Medio | Alinear con router para mensajes ambiguos |
| AI_AGENT_Postventa | Code - Return Agent Result | code | Normalizar resultado final | output LLM + input | `handoff_to_human`, `service_code`, `source_*` | `response_text` útil para envío | Medio | Mantener bloqueo de auto reply |
| AI_AGENT_Sales | Code - Build DeepSeek Payload | code | Respuesta comercial | contexto general | prompt LLM | reglas finas de continuidad postventa | Medio | Incorporar heurísticas de continuidad |
| AI_AGENT_Sales | Code - Validate Output | code | Bloquear baja confianza/riesgo | output LLM | fallback/handoff | n/a | Bajo | Mantener |
| AI_AGENT_Sales | Code - Return Agent Result | code | Rehidratar campos críticos | output validado + contexto | `input_event`, `case_update`, `service_context` | `manual_reply`, `whatsapp_window_open` | Medio | Propagar flags conversacionales |
| AI_AGENT_SAC | Code - Build DeepSeek Payload | code | Clasificar reclamo/garantía | contexto | prompt LLM | n/a | Bajo | Mantener |
| AI_AGENT_SAC | Code - Return Agent Result | code | Forzar revisión humana | output LLM + input | `requires_human`, `blocked`, `next_steps` | control explícito sobre `message.text` downstream | Medio | Vaciar texto si siempre habrá handoff |
| AI_AGENT_ResponsePolicy | Code - Normalize ResponsePolicy Input | code | Preparar policy input | final_case, handoff, history | input policy | n/a | Bajo | Mantener |
| AI_AGENT_ResponsePolicy | MySQL - Get Recent Conversation For Policy | mySql | Traer historial reciente | `wa_id`/contexto | compact recent | criterio por caso no explícito | Medio | Preferir `conversation_case_id` |
| AI_AGENT_ResponsePolicy | Code - Build DeepSeek Payload | code | Prompt de reply/no_action | contexto + historial | payload LLM | n/a | Medio | Mantener |
| AI_AGENT_ResponsePolicy | Code - Validate ResponsePolicy Output | code | Guardrails anti spam/manual reply | output LLM + history | fallback o reply | reroute no ejecutable | Alto | Si `route_hint` exige reroute, generar acción real |
| AI_AGENT_ResponsePolicy | Code - Build ResponsePolicy Result | code | Preparar envío | output validado | `send_request`, `allowed_to_send` | acción de reroute | Medio | Convertir `route_hint` a destino operativo |
| OPS_Response_Executor | Code - Normalize Executor Input | code | Unificar outputs de agentes | output agente/policy | payload estándar executor | `manual_reply`, `suppress_auto_reply`, `whatsapp_window_open` | Alto | Propagar y validar esos flags |
| OPS_Response_Executor | Code - Validate Auto Reply Rules | code | Bloquear envíos inseguros | payload executor | `allowed_to_send`, `blocks` | `manual_reply`, `suppress_auto_reply`, `whatsapp_window_open` | Alto | Agregar guardrails faltantes |
| OPS_Response_Executor | Code - Build Executor Result | code | Armar `send_request` | payload validado | `recipient_phone`, `text`, `phone_number_id` | `conversation_case_id` | Medio | Propagar `conversation_case_id` al sender |
| OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | code | Preparar send real | `send_request` + contexto | `meta_payload`, `outbound_context` | n/a | Alto | Mantener, pero usar URL dinámica por `phone_number_id` |
| OPS_Response_Executor_SendWhatsApp | MySQL - Check Recent Exact Duplicate | mySql | Antiduplicado 10 min | `wa_id`, `message_text` | fila duplicada o vacío | `conversation_case_id` | Medio | Incluir caso/acción en estrategia de dedupe |
| OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | code | Persistir outbound | send response + contexto | insert SQL | `conversation_case_id` en INSERT | Crítico | Insertar `conversation_case_id` |
| OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | code | Actualizar caso tras envío | outbound context | update SQL | WHERE por `case_id`/`active_case_key` | Crítico | No depender solo de `wa_id` |
| OPS_Response_Executor_SendWhatsApp | Code - Return Send Result | code | Resumen envío | resultado SQL/HTTP | `sent`, `recipient_phone` | `conversation_case_id` en resultado | Medio | Exponer `conversation_case_id` |
| OPS_Handoff_Manager | MySQL - Get Existing Active Case | mySql | Buscar caso actual | `wa_id` | caso existente | `source_*`, `service_code` en WHERE | Alto | Desambiguar por contexto de servicio |
| OPS_Handoff_Manager | Code - Prepare Create Case Query | code | Crear caso | handoff input | insert SQL | clave fina por `source_*`/`id_order` | Alto | Fortalecer `active_case_key` |
| OPS_Handoff_Manager | Code - Prepare Queue Update | code | Marcar cola fuente | final case + service context | update SQL | n/a | Medio | Mantener |
| OPS_Handoff_Manager | Code - Decide Internal Notification | code | Política anti duplicado email | historial + caso | `should_notify`, reason | `suppress_mail` explícito | Medio | Respetar `suppress_mail` como bloqueo duro |
| OPS_Handoff_Manager | MySQL - Mark Case Notified | mySql | Persistir `notification_sent` | case_id | update SQL | n/a | Bajo | Mantener |
| OPS_Handoff_Manager | Code - Return Handoff Result | code | Generar `response_policy_input` | caso final | payload a ResponsePolicy | n/a | Bajo | Mantener |
| OPS_Case_Closer | Code - Prepare Case Close | code | Preparar cierre y linkage | close candidate + contexto | queries SQL | n/a | Alto | Mantener selección por `case_id` primero |
| OPS_Case_Closer | MySQL - Close Conversation Case | mySql | Cerrar caso | query preparada | affected rows | n/a | Bajo | Mantener |
| OPS_Case_Closer | MySQL - Link Inbound Message To Closed Case | mySql | Linkear inbound a caso | `conversation_message_id` o `provider_message_id` | affected rows | n/a | Bajo | Mantener |
| OPS_Case_Closer | Code -  Return Close Result | code | Consolidar resultado | salidas SQL | `ok`, `closed`, `suppress_mail` | lógica no-source incorrecta | Crítico | Corregir `ok` cuando no hay source update requerida |

## 4. Trazabilidad campo por campo

| campo | aparece en workflows/nodos | dónde se transforma | dónde puede perderse | consecuencia si llega `null` | recomendación |
|---|---|---|---|---|---|
| `wa_id` | WA_00, WA_01, Router, agentes, ResponsePolicy, Executor, SendWhatsApp, Handoff, CaseCloser | normalización Chile en varios nodos | Executor y Sender bloquean o hacen fallback | no se responde o se actualiza caso incorrecto | mantener como identificador base, pero no único |
| `phone_number_id` | WA_00, Router, agentes, ResponsePolicy, Executor, SendWhatsApp, Handoff | defaults hardcodeados | cuando viene vacío se reemplaza por valor fijo | se envía por número emisor incorrecto | eliminar hardcodes y usar valor contextual |
| `conversation_case_id` | WA_01, Handoff, SendWhatsApp, CaseCloser | se arma desde `final_case` o `case_update` | se pierde en INSERT outbound | se rompe trazabilidad mensaje-caso | insertarlo siempre en `n8n_conversation_messages` |
| `active_case_key` | WA_01, Handoff, CaseCloser | se genera en Handoff | lookup por `wa_id` ignora la clave | casos mezclados | usarla para recuperar y cerrar casos |
| `service_code` | WA_01, Router, agentes, Handoff, Sender, Closer | normalización `armado`/`mantencion` a postventa_* | puede degradarse a `organic_whatsapp` | mala ruta de agente/cola | tratarlo como obligatorio tras resolver contexto |
| `department` | WA_01, Router, agentes, Handoff, Sender, Closer | router y agentes la reescriben | puede quedar genérica `SAC` | deriva al equipo incorrecto | preservar origen y última decisión |
| `source_table` | WA_01, Router, agentes, Handoff, Sender, Closer | se infiere desde service context | se pierde en input mínimo WA_00 | no actualiza cola fuente | propagar desde resolver en adelante |
| `source_id` | WA_01, Router, agentes, Handoff, Sender, Closer | se infiere por servicio | mismo punto que `source_table` | no se cierra/actualiza el registro correcto | tratar `source_table + source_id` como llave operativa |
| `id_order` | WA_01, Router, agentes, Handoff, Sender, Closer | enriquecimiento desde contexto cliente/servicio | si el contexto no se resuelve bien | baja trazabilidad operacional | conservar en todo branch postventa |
| `id_customer` | WA_01, Router, agentes, Handoff, Sender, Closer | enriquecimiento desde contexto | puede quedar solo en customer_context | joins débiles y peor auditoría | copiarlo al payload operativo final |
| `invoice_number` | WA_01, Router, agentes, Handoff, Sender, Closer | enriquecimiento desde contexto | igual que `id_order` | peor soporte y lookup | mantenerlo como campo de apoyo |
| `contact_name` | WA_00, agentes, Sender, Handoff | se hidrata desde input o customer context | baja criticidad | emails o mensajes internos menos útiles | mantener |
| `message_text` | WA_00, WA_01, Router, agentes, Executor, Closer | normalización y compactado | puede vaciarse en agentes con handoff | sender sin texto | separar `inbound_text` de `response_text` |
| `response_text` | no es canónico; se deriva a `message.text` | Executor lo mapea desde `message.text`/`response_text` | en varios agentes no existe explícitamente | `missing_message_text` | normalizar un único nombre |
| `recipient_phone` | ResponsePolicy, Executor, SendWhatsApp | se construye por fallback encadenado | si faltan `wa_id`/`phone_normalized` | no hay envío | calcularlo una vez y preservarlo |
| `allowed_to_send` | ResponsePolicy, Executor | ResponsePolicy y Executor lo recalculan | puede diferir entre capas | bloqueos difíciles de explicar | consolidar una sola fuente de verdad |
| `blocked` | Resolver, agentes, ResponsePolicy, Executor, Handoff | distintos significados según workflow | riesgo de semántica inconsistente | respuestas bloqueadas o handoffs innecesarios | documentar niveles de bloqueo |
| `final_action` | Router, agentes, Sender, Closer | se normaliza varias veces | puede degradarse en switches intermedios | rama incorrecta | usar enumeración única |
| `requires_human` | Router, Postventa, SAC, ResponsePolicy, Executor, Handoff, Closer | reglas de riesgo/handoff | Sender solo lo preserva indirectamente | auto reply indebido | validarlo también en Sender |
| `close_reason` | Router, Closer | Router lo genera, Closer lo consume | puede no existir en cierres por thanks | cierre opaco | mantener catálogo explícito |
| `suppress_mail` | Router, Closer | Router lo setea en cierres | Handoff no lo usa como bloqueo duro | emails internos innecesarios | honrarlo en `Decide Internal Notification` |
| `suppress_auto_reply` | no se ve como guardrail efectivo downstream | n/a | Executor no lo evalúa | reply después de decisión de supresión | propagarlo y validarlo |
| `manual_reply` | ResponsePolicy, Handoff | se detecta desde historial | Executor no lo revisa | reply después de intervención humana | convertirlo en bloqueo duro también en Executor |
| `whatsapp_window_open` | no aparece como guardrail operativo claro | n/a | se pierde antes de Sender | riesgo de intentar reply fuera de ventana | decidir si se controla aquí o en otro workflow |

## 5. Auditoría específica de Response Executor

Qué espera `OPS_Response_Executor`:

- `decision.action_type`
- `decision.requires_human`
- `decision.allowed_to_auto_reply`
- `decision.confidence`
- `decision.risk_level`
- `message.text`
- `input_event.wa_id` o `input_event.phone_normalized`
- `input_event.phone_number_id`

Qué recibe desde agentes:

- Sales puede llegar con `reply`, `ask_missing_data`, `request_quote_tool` o handoff
- Postventa y SAC llegan bloqueados hacia handoff, no deberían terminar aquí salvo desvío lógico
- ResponsePolicy puede llegar con `send_request` listo

Cuándo `allowed_to_send` queda `false`:

- `missing_wa_id`
- `missing_phone_number_id`
- `safety_blocked`
- `requires_human`
- `auto_reply_not_allowed`
- `high_risk`
- `low_confidence`
- `invalid_auto_reply_action`
- `missing_message_text`
- `message_too_long`
- `unsupported_channel`
- `tool_required`

Causas probables de `missing_wa_id`:

- pérdida del identificador en el paso WA_00 -> WA_01 -> agente
- output de agente que conserva `message` pero no rehidrata `input_event`
- uso de branch que solo preserva `customer_context` parcial

Causas probables de `missing_text`:

- agentes de handoff con `message.text = ""`
- ResponsePolicy con `no_action`
- fallback por parseo inválido de modelo

Causas probables de `recipient_phone = null`:

- `allowed_to_send = false`
- `input_event.phone_normalized` y `wa_id` vacíos
- `customer_context.phone` ausente

Riesgo de no responder al cliente:

- alto cuando el modelo devuelve una respuesta válida pero `manual_reply`, `suppress_auto_reply` o `whatsapp_window_open` no están bien representados y otra capa decide distinto

Riesgo de responder duplicado:

- moderado en Executor
- alto en Sender, porque el dedupe exacto solo mira `wa_id + message_text + 10 minutos`

Riesgo de responder después de `manual_reply`:

- alto
- ResponsePolicy sí protege este caso
- Executor no lo revisa y asume que la capa previa ya resolvió ownership humano

Diagnóstico:

`OPS_Response_Executor` es una segunda línea de validación razonable, pero hoy no consume tres señales que sí importan operativamente: `manual_reply`, `suppress_auto_reply` y `whatsapp_window_open`. Eso deja una ventana donde un payload mal formado puede llegar a envío pese a que la conversación ya es humana o debía quedar silenciada.

## 6. Auditoría específica de SEND_WHATSAPP

Cómo construye `recipient_phone`:

- prioridad: `send_request.recipient_phone`
- luego `input_event.phone_normalized`
- luego `input_event.wa_id`
- luego `final_case.wa_id`
- luego `customer_context.phone`

Cómo usa `phone_number_id`:

- lo incorpora en `outbound_context`
- lo usa para construir la metadata
- pero la URL HTTP está fija en `https://graph.facebook.com/v25.0/1030337916832905/messages`
- por tanto, el flujo aparenta ser dinámico, pero el endpoint efectivo no lo es

Cómo maneja `text`:

- bloquea `missing_text_body`
- bloquea `text_too_long` si supera 4000 caracteres
- si pasa validación, envía como `text.body`

Cómo registra outbound:

- inserta en `n8n_conversation_messages`
- no inserta en `n8n_wa_inbound_messages`
- para un workflow outbound eso no es un error en sí, pero la pregunta operativa es clara: no hay insert outbound en una tabla tipo `n8n_wa_outbound_messages`; el registro queda solo en `n8n_conversation_messages`

Si actualiza `n8n_conversation_messages`:

- sí, inserta un registro outbound
- no preserva `conversation_case_id` en el INSERT, aunque el valor sí existe en `outbound_context`

Si preserva `conversation_case_id`:

- no en el INSERT outbound
- solo lo mantiene en memoria del payload

Riesgos concretos:

1. P0: pérdida de trazabilidad por no insertar `conversation_case_id`
2. P0: update de caso por `wa_id` solamente
3. P1: hardcode de URL Meta contra `phone_number_id` dinámico
4. P1: dedupe exacto demasiado estrecho; evita duplicado textual, no duplicado semántico

## 7. Auditoría específica de Handoff Manager

Cuándo deriva a humano:

- cuando los agentes lo indican
- cuando crea o actualiza caso con `status = human_required`
- cuando riesgo o validación empujan a `handoff_to_human`

Cuándo envía email:

- si `Code - Decide Internal Notification` calcula `should_notify = true`
- nuevos casos, no notificados, escalación de prioridad, cambio de departamento, riesgo alto nuevo o expiración de cooldown

Si puede enviar emails duplicados:

- sí, parcialmente mitigado
- hay cooldown de 120 minutos y control por `notification_sent`
- pero no veo `suppress_mail` como bloqueo duro en la política

Si respeta `suppress_mail`:

- no de forma explícita y central
- Router y Closer generan `suppress_mail`, pero `Decide Internal Notification` decide por contexto y mensajes, no por ese flag

Si respeta `manual_reply`:

- parcialmente
- `hasRecentManualReply()` suprime notificación interna en 30 minutos
- eso es bueno, pero no cubre otros escenarios de ownership prolongado

Si actualiza `notification_sent`:

- sí, `MySQL - Mark Case Notified` actualiza `notification_sent = 1`

Si deja el caso en `human_required` correctamente:

- sí en términos de payload final
- no necesariamente en términos de identidad del caso, porque la búsqueda de caso existente usa `wa_id` como criterio principal

Hallazgos:

- `MySQL - Get Existing Active Case` es ambiguo si un mismo número tiene más de un caso abierto
- `active_case_key = ${waId}|${serviceCode}|open` es demasiado grueso; no incorpora `source_id`, `id_order` ni otro discriminador estable
- existe `Code - Mock Handoff Input` con datos de prueba que incluyen PII simulada; cualquier uso documental debe redactarse como `[REDACTED]`

## 8. Auditoría específica de Case Closer

`close_reason` aceptados u observados:

- `rejected_by_customer`
- `conversation_closed_by_customer`
- `case_update.case_type` como fallback

`final_action` generada:

- `auto_closed_rejected_by_customer`
- `auto_closed`

Si actualiza `n8n_conversation_cases`:

- sí
- prioridad de WHERE:
  1. `id = caseId`
  2. `active_case_key = ...`
  3. `wa_id + source_table + source_id`
  4. `wa_id + id_order`

Si actualiza `source_table/source_id`:

- sí, cuando la fuente es `n8n_postventa_queue` o `n8n_mantenciones_cardio_queue`

Si cierra correctamente `n8n_postventa_queue`:

- sí en la query preparada, sujeto a que `source_id` o `(id_order + phone_normalized)` sean correctos

Si bloquea respuesta automática posterior:

- sí, devuelve `allowed_to_auto_reply = false`

Si evita mail/handoff posterior:

- sí en payload, con `suppress_mail = true` y `suppress_handoff = true`
- no puedo confirmar que todas las capas downstream respeten esos flags

Qué pasa si falta `case_id`, `source_table` o `source_id`:

- si faltan `case_id`, `active_case_key` y combinaciones alternativas, lanza error
- si `source_table` no aplica, entra a rama `No Source Update Needed`
- problema: `Code - Return Close Result` deja `sourceClosed = false` en esa rama y entonces `ok = false`, aunque la ruta era correcta

Diagnóstico:

El mayor bug de `OPS_Case_Closer` no está en la query de cierre sino en la confirmación final. Cuando no corresponde actualizar una cola fuente, la ejecución puede quedar marcada como fallida por lógica de consolidación, no por fallo real de cierre.

## 9. Auditoría de prompts

Contradicciones relevantes:

1. Router vs Postventa
   - Router permite override de historial postventa si la intención nueva es comercial/logística/riesgo
   - Postventa instruye que mensajes ambiguos como `sí`, `me interesa`, `ok`, `cuánto sale` deben leerse dentro del contexto postventa y no como venta orgánica
   - Riesgo: la frontera entre continuidad postventa y cambio comercial queda repartida entre dos prompts

2. Router vs Sales
   - Router ya clasifica shifts explícitos desde postventa hacia ventas
   - Sales no contiene reglas fuertes sobre continuidad postventa
   - Riesgo: si Sales recibe una conversación limítrofe, podría responder comercialmente sin toda la cautela contextual del router

3. ResponsePolicy vs Router/Handoff
   - ResponsePolicy solo decide `reply` o `no_action`
   - el prompt admite `route_hint = reroute_required`
   - pero el resultado final no cambia la ruta del flujo
   - Riesgo: la policy detecta necesidad de reroute, pero el sistema no la ejecuta

4. SAC vs capas downstream
   - SAC es explícito en que el caso requiere humano
   - si `message.text` llega poblado y otra capa no respeta `requires_human`, hay riesgo de reply indebido

Interpretación de frases clave:

- `no gracias`
  - Router lo trata como candidato a cierre
  - Closer lo puede convertir en `rejected_by_customer`
  - Coherencia general: buena

- `me interesa`
  - en postventa puede significar continuidad operacional
  - en ventas puede significar interés comercial
  - mayor punto de ambigüedad actual

- `sí`
  - ResponsePolicy lo considera débil si no agrega intención
  - Postventa lo considera continuidad si existe contexto
  - correcto, pero depende demasiado del contexto resuelto

- `ok`
  - ResponsePolicy tiende a `no_action`
  - Postventa puede usarlo como continuidad contextual
  - aceptable, pero puede disparar cierres demasiado conservadores o silencio excesivo

- `cuánto sale`
  - Router y Postventa lo tratan como posible continuidad postventa cuando existe contexto operacional
  - Sales lo trataría como cotización/herramienta
  - aquí conviene una sola regla fuente

Cómo evitar saludos repetidos:

- ResponsePolicy tiene la mejor defensa del sistema: anti spam, `manual_reply`, detección de mensajes débiles y comparación con último bot outbound

## 10. Auditoría SQL y timestamps

Hallazgos SQL:

- Se usa `CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')` de forma consistente en la mayoría de los workflows con SQL
- No observé `NOW()` ni `CURRENT_TIMESTAMP` dominando las queries críticas revisadas
- `OPS_Response_Executor` no toca SQL
- `AI_AGENT_ResponsePolicy` tampoco hace inserts/updates SQL

Queries frágiles:

- `WA_01_Context_Resolver -> MySQL - Get Active Case`
  - lookup por `wa_id`
  - riesgo: múltiples casos abiertos por mismo número

- `OPS_Handoff_Manager -> MySQL - Get Existing Active Case`
  - lookup por `wa_id`
  - mismo riesgo

- `OPS_Response_Executor_SendWhatsApp -> Code - Prepare Update Case Query`
  - `WHERE wa_id = ... AND status NOT IN (...) ORDER BY updated_at DESC LIMIT 1`
  - riesgo P0 de actualizar el caso equivocado

- `OPS_Case_Closer`
  - robusto en prioridad de lookup
  - mejor que Sender y Handoff en identidad de caso

INSERT incompletos:

- `OPS_Response_Executor_SendWhatsApp -> INSERT INTO n8n_conversation_messages`
  - falta `conversation_case_id`

UPDATE que dependen solo de `wa_id`:

- Resolver active case
- Handoff existing case
- Sender update case

Queries que pueden perder `conversation_case_id`:

- insert outbound de Sender

Queries que no usan `source_table/source_id` pudiendo hacerlo:

- active case lookup en Resolver
- existing case lookup en Handoff
- case update post-send en Sender

Queries que podrían cerrar casos incorrectos:

- Closer es aceptable en prioridad
- el mayor problema del Closer es el `ok=false` falso negativo, no el WHERE principal

Nota de timestamp:

- En JavaScript de Handoff y ResponsePolicy se parsean fechas asumiendo `-04:00`
- eso es consistente con la regla pedida, pero sigue siendo frágil ante cambios estacionales si la operación alguna vez depende de horario local real

## 11. Hallazgos priorizados

### H-01

- severidad: P0
- workflow: `OPS_Response_Executor_SendWhatsApp`
- nodo: `Code - Prepare Insert Outbound Message Query`
- evidencia: el `INSERT INTO n8n_conversation_messages` no incluye `conversation_case_id`, aunque `outbound_context` sí lo calcula
- impacto: se pierde trazabilidad entre mensaje outbound y caso conversacional
- corrección recomendada: agregar `conversation_case_id` al INSERT y poblarlo desde `outbound_context`
- tipo: SQL

### H-02

- severidad: P0
- workflow: `OPS_Response_Executor_SendWhatsApp`
- nodo: `Code - Prepare Update Case Query`
- evidencia: el `UPDATE n8n_conversation_cases` usa `WHERE wa_id = ... ORDER BY updated_at DESC LIMIT 1`
- impacto: puede actualizar el caso equivocado cuando un mismo número tiene más de un caso abierto
- corrección recomendada: priorizar `case_id`, luego `active_case_key`, luego `wa_id + source_table + source_id`
- tipo: SQL

### H-03

- severidad: P0
- workflow: `OPS_Case_Closer`
- nodo: `Code -  Return Close Result`
- evidencia: si `source_table` no es `n8n_postventa_queue` ni `n8n_mantenciones_cardio_queue`, fija `sourceRouteOk = noSourceExecuted` pero `sourceClosed = false`, por lo que `ok` queda falso
- impacto: cierres correctos pueden reportarse como fallidos
- corrección recomendada: considerar la rama `No Source Update Needed` como cierre válido cuando el cierre del caso y el link inbound fueron correctos
- tipo: código

### H-04

- severidad: P0
- workflow: `OPS_Response_Executor_SendWhatsApp`
- nodo: `HTTP Request`
- evidencia: URL fija `https://graph.facebook.com/v25.0/1030337916832905/messages`
- impacto: el flujo ignora `phone_number_id` dinámico y puede enviar por la línea incorrecta
- corrección recomendada: construir la URL con el `phone_number_id` efectivo del payload
- tipo: conexión de nodos

### H-05

- severidad: P1
- workflow: `WA_01_Context_Resolver`
- nodo: `MySQL - Get Active Case`
- evidencia: búsqueda de caso activo centrada en `wa_id`
- impacto: mezcla de contextos, respuestas sobre caso incorrecto, ambigüedad operativa
- corrección recomendada: usar `conversation_case_id`, `active_case_key` o `source_*` cuando existan
- tipo: SQL

### H-06

- severidad: P1
- workflow: `OPS_Handoff_Manager`
- nodo: `MySQL - Get Existing Active Case` y `Code - Prepare Create Case Query`
- evidencia: lookup por `wa_id` y `active_case_key = waId|serviceCode|open`
- impacto: colisión entre casos del mismo número dentro del mismo servicio
- corrección recomendada: enriquecer llave con `source_table`, `source_id` o `id_order`
- tipo: SQL/código

### H-07

- severidad: P1
- workflow: `OPS_Response_Executor`
- nodo: `Code - Validate Auto Reply Rules`
- evidencia: no revisa `manual_reply`, `suppress_auto_reply` ni `whatsapp_window_open`
- impacto: reply automático en conversación humana o suprimida
- corrección recomendada: agregar esas validaciones como bloqueos duros
- tipo: código

### H-08

- severidad: P1
- workflow: `OPS_Handoff_Manager`
- nodo: `Code - Decide Internal Notification`
- evidencia: la política mira cooldown, prioridad y `manual_reply`, pero no veo `suppress_mail` como veto central
- impacto: correos internos innecesarios después de cierres o rechazos
- corrección recomendada: incorporar `suppress_mail` como condición de bloqueo antes de cualquier notificación
- tipo: código

### H-09

- severidad: P2
- workflow: `AI Orchestrator - Router Master2️⃣` y `AI_AGENT_Postventa`
- nodo: prompts y retorno
- evidencia: frases ambiguas como `me interesa`, `sí`, `ok`, `cuánto sale` tienen semántica compartida pero distribuida
- impacto: arquitectura frágil y clasificación inconsistente
- corrección recomendada: definir una sola tabla de interpretación contextual y reutilizarla
- tipo: prompt/código

### H-10

- severidad: P2
- workflow: `AI_AGENT_ResponsePolicy`
- nodo: `Code - Build ResponsePolicy Result`
- evidencia: `route_hint` sobrevive en resultado, pero la acción final solo queda en `reply`/`no_action`
- impacto: la policy detecta reroute, pero el flujo no actúa
- corrección recomendada: mapear `route_hint = reroute_required` a un destino real
- tipo: código

### H-11

- severidad: P2
- workflow: `AI_AGENT_SAC`
- nodo: `Code - Return Agent Result`
- evidencia: el caso queda humano/bloqueado, pero `message.text` puede seguir presente
- impacto: dependencia excesiva de capas posteriores para no enviar
- corrección recomendada: vaciar texto o etiquetarlo explícitamente como no enviable
- tipo: código

### H-12

- severidad: P2
- workflow: varios
- nodo: defaults de `phone_number_id`
- evidencia: aparece `1030337916832905` hardcodeado en Executor, Sender y Handoff
- impacto: debt técnica y riesgo de línea incorrecta
- corrección recomendada: centralizar resolución del número emisor
- tipo: código/conexión

### H-13

- severidad: P3
- workflow: `OPS_Handoff_Manager`
- nodo: `Code - Mock Handoff Input`
- evidencia: hay PII simulada en datos de prueba
- impacto: riesgo documental y de pruebas
- corrección recomendada: mantener esos valores fuera de documentación y tratarlos como `[REDACTED]`
- tipo: limpieza

### H-14

- severidad: P3
- workflow: varios
- nodo: parseo JS de fechas
- evidencia: parseos locales fuerzan `-04:00`
- impacto: fragilidad estacional
- corrección recomendada: documentar la suposición o resolver timezone de forma explícita
- tipo: deuda técnica

## 12. Top 10 acciones recomendadas

1. Agregar `conversation_case_id` al INSERT outbound de `n8n_conversation_messages`.
2. Cambiar el `UPDATE n8n_conversation_cases` post-envío para que no dependa solo de `wa_id`.
3. Corregir `OPS_Case_Closer` para que la rama sin `source_table` operativa pueda terminar con `ok = true`.
4. Reemplazar la URL hardcodeada de Meta por una URL basada en `phone_number_id`.
5. Hacer que Resolver y Handoff recuperen caso por `case_id`/`active_case_key`/`source_*` antes de caer a `wa_id`.
6. Fortalecer `active_case_key` con discriminadores reales como `source_table`, `source_id` o `id_order`.
7. Añadir en Executor bloqueos explícitos para `manual_reply`, `suppress_auto_reply` y `whatsapp_window_open`.
8. Hacer que Handoff respete `suppress_mail` como veto absoluto a notificación interna.
9. Convertir `route_hint = reroute_required` de ResponsePolicy en una ruta operacional real.
10. Unificar la interpretación de mensajes ambiguos (`sí`, `ok`, `me interesa`, `cuánto sale`) en una sola capa fuente.

## 13. Limitaciones

Esto no se puede confirmar solo con workflows exportados:

- si los nodos HTTP y MySQL están conectados con credenciales sanas
- si los outputs reales de ejecuciones respetan siempre la forma esperada
- si hay datos anómalos en tablas que hagan fallar los WHERE correctos
- si existe otra lógica externa que compense parte de estos problemas

Requeriría revisar:

- executions completas, especialmente ramas con `manual_reply`, cierres y reingresos
- MySQL read-only para validar cardinalidad real de casos por `wa_id`
- logs de n8n para ver qué ramas corren en producción y con qué payload
- casos reales del HUB para verificar cuándo un mismo número mantiene más de un caso abierto

Sanitización aplicada en este reporte:

- no se incluyen teléfonos, correos, RUT, tokens ni URLs con tokens reales
- cualquier dato de prueba con PII del workflow mock debe tratarse como `[REDACTED]`
