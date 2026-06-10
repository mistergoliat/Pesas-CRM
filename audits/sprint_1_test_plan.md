# Sprint 1 Test Plan

## Objetivo

Validar manualmente los cambios propuestos del Sprint 1 sobre:

- salida WhatsApp
- trazabilidad de caso
- cierre
- supresion de respuestas
- supresion de notificaciones internas

Este plan asume pruebas manuales en n8n sobre copias de trabajo o ejecuciones controladas. No requiere editar Router ni prompts.

## Preparacion minima

- Tener a mano los workflows permitidos:
  - `OPS_Response_Executor`
  - `OPS_Response_Executor_SendWhatsApp`
  - `OPS_Case_Closer`
  - `OPS_Handoff_Manager`
- Preparar payloads de prueba con y sin:
  - `conversation_case_id`
  - `active_case_key`
  - `source_table`
  - `source_id`
  - `id_order`
  - `manual_reply`
  - `suppress_auto_reply`
  - `whatsapp_window_open`
  - `suppress_mail`
- Verificar en modo test que no se expongan secretos en logs

## Checklist general

- [ ] No hay fallback silencioso a `1030337916832905`
- [ ] El sender bloquea si falta `phone_number_id`
- [ ] El insert outbound guarda `conversation_case_id` cuando existe
- [ ] El sender emite warning cuando `conversation_case_id` falta
- [ ] El update de caso no usa `wa_id` solo
- [ ] El update de caso se salta con warning si la identidad es insuficiente
- [ ] Executor bloquea por `manual_reply`
- [ ] Executor bloquea por `suppress_auto_reply`
- [ ] Executor bloquea por ventana cerrada salvo template
- [ ] Case Closer marca `ok = true` cuando no se requiere source queue y el cierre es valido
- [ ] Handoff Manager no notifica si `suppress_mail = true`

## Casos de prueba

### T-01 Respuesta automatica normal con caso existente

- Objetivo:
  - validar happy path con identidad completa
- Workflows/nodos:
  - `OPS_Response_Executor`
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - `conversation_case_id` presente
  - `phone_number_id` presente
  - `manual_reply = false`
  - `suppress_auto_reply = false`
  - `whatsapp_window_open = true`
- Payload minimo:
  - `decision.action_type = "reply"`
  - `decision.allowed_to_auto_reply = true`
  - `message.text` con contenido
  - `input_event.wa_id`
  - `input_event.phone_number_id`
  - `conversation_case_id`
- Pasos:
  1. Ejecutar `Code - Normalize Executor Input`
  2. Ejecutar `Code - Validate Auto Reply Rules`
  3. Ejecutar `Code - Build Executor Result`
  4. Ejecutar `Code - Build Meta WhatsApp Payload`
  5. Ejecutar `Code - Prepare Insert Outbound Message Query`
  6. Ejecutar `Code - Prepare Update Case Query`
- Esperado:
  - `allowed_to_send = true`
  - `send_prepared = true`
  - `conversation_case_id` presente en insert
  - `identity_strategy = "conversation_case_id"`
  - sin warnings

### T-02 Respuesta automatica con `conversation_case_id`

- Objetivo:
  - confirmar prioridad 1 del update de caso
- Workflows/nodos:
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - `conversation_case_id` presente
  - `active_case_key` tambien puede estar presente, pero no debe ganar prioridad
- Pasos:
  1. Ejecutar `Code - Build Meta WhatsApp Payload`
  2. Ejecutar `Code - Prepare Update Case Query`
- Esperado:
  - `case_update_execution.identity_strategy = "conversation_case_id"`
  - query usa `WHERE id = ...`
  - no usa `wa_id + source_table` ni `wa_id + id_order`

### T-03 Respuesta automatica sin `conversation_case_id` pero con `active_case_key`

- Objetivo:
  - confirmar prioridad 2
- Workflows/nodos:
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - `conversation_case_id = null`
  - `active_case_key` presente
- Pasos:
  1. Ejecutar `Code - Build Meta WhatsApp Payload`
  2. Ejecutar `Code - Prepare Update Case Query`
- Esperado:
  - `identity_strategy = "active_case_key"`
  - query usa `WHERE active_case_key = ...`
  - no aparece warning `insufficient_case_identity_for_update`

### T-04 Caso con mismo `wa_id` y dos casos abiertos

- Objetivo:
  - validar que ya no exista update ambiguo por `wa_id` solo
- Workflows/nodos:
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - dos casos abiertos del mismo `wa_id`
  - payload sin `conversation_case_id`
  - payload sin `active_case_key`
  - payload sin `source_table/source_id`
  - payload sin `id_order`
- Pasos:
  1. Ejecutar `Code - Prepare Update Case Query`
- Esperado:
  - `case_update_execution.skipped = true`
  - warning `insufficient_case_identity_for_update`
  - query no-op `WHERE 0 = 1`
  - no se produce update ambiguo

### T-05 `manual_reply` reciente

- Objetivo:
  - validar bloqueo duro de auto reply
- Workflows/nodos:
  - `OPS_Response_Executor`
- Preconditions:
  - `manual_reply = true`
  - resto de condiciones validas
- Pasos:
  1. Ejecutar `Code - Normalize Executor Input`
  2. Ejecutar `Code - Validate Auto Reply Rules`
  3. Ejecutar `Code - Build Executor Result`
- Esperado:
  - `allowed_to_send = false`
  - bloque `manual_reply_active`
  - `result.flags.manual_reply = true`
  - `send_request.send_prepared = false`

### T-06 `suppress_auto_reply = true`

- Objetivo:
  - validar veto duro de supresion
- Workflows/nodos:
  - `OPS_Response_Executor`
- Preconditions:
  - `suppress_auto_reply = true`
  - mensaje reply valido
- Pasos:
  1. Ejecutar `Code - Normalize Executor Input`
  2. Ejecutar `Code - Validate Auto Reply Rules`
- Esperado:
  - `allowed_to_send = false`
  - bloque `auto_reply_suppressed`
  - flag preservado en salida final

### T-07 `whatsapp_window_open = false`

- Objetivo:
  - bloquear reply libre fuera de ventana
- Workflows/nodos:
  - `OPS_Response_Executor`
- Preconditions:
  - `whatsapp_window_open = false`
  - `template_required = false`
- Pasos:
  1. Ejecutar `Code - Validate Auto Reply Rules`
- Esperado:
  - `allowed_to_send = false`
  - bloque `whatsapp_window_closed`

### T-08 `whatsapp_window_open = false` pero `template_required = true`

- Objetivo:
  - confirmar excepcion permitida por template
- Workflows/nodos:
  - `OPS_Response_Executor`
- Preconditions:
  - `whatsapp_window_open = false`
  - `message.template_required = true`
  - demas condiciones validas
- Pasos:
  1. Ejecutar `Code - Validate Auto Reply Rules`
- Esperado:
  - no aparece bloque `whatsapp_window_closed`
  - el resultado depende del resto de validaciones

### T-09 `no gracias` / `rejected_by_customer`

- Objetivo:
  - validar cierre con suppression posterior
- Workflows/nodos:
  - `OPS_Case_Closer`
  - `OPS_Handoff_Manager` solo si se quiere confirmar que no haya mail posterior
- Preconditions:
  - payload de cierre con `close_reason = "rejected_by_customer"`
- Pasos:
  1. Ejecutar `Code - Prepare Case Close`
  2. Ejecutar `Code -  Return Close Result`
- Esperado:
  - `final_action` de cierre
  - `suppress_mail = true`
  - `allowed_to_auto_reply = false`

### T-10 Cierre sin `source_table`

- Objetivo:
  - validar que desaparezca el falso negativo
- Workflows/nodos:
  - `OPS_Case_Closer`
- Preconditions:
  - caso con identidad suficiente para cerrar
  - `source_table = null`
  - rama `Cpde - No Source Update Needed` ejecutada
- Pasos:
  1. Ejecutar `Code - Prepare Case Close`
  2. Simular salida de `Cpde - No Source Update Needed`
  3. Ejecutar `Code -  Return Close Result`
- Esperado:
  - `source_update_required = false`
  - `source_closed = true`
  - `source_status = "not_required"`
  - `ok = true` si cierre e inbound link fueron validos

### T-11 `suppress_mail = true`

- Objetivo:
  - validar veto duro de notificacion interna
- Workflows/nodos:
  - `OPS_Handoff_Manager`
- Preconditions:
  - payload con `suppress_mail = true` o `case_update.suppress_mail = true`
- Pasos:
  1. Ejecutar `Code - Decide Internal Notification`
- Esperado:
  - `internal_notification_policy.should_notify = false`
  - `reason = "suppressed_by_upstream"`
  - se preserva `suppress_mail = true` en auditoria del nodo

### T-12 Insert outbound sin `conversation_case_id`

- Objetivo:
  - validar insert tolerante con warning
- Workflows/nodos:
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - payload valido para enviar
  - `conversation_case_id = null`
- Pasos:
  1. Ejecutar `Code - Prepare Insert Outbound Message Query`
  2. Ejecutar `Code - Return Send Result`
- Esperado:
  - insert usa `NULL` en `conversation_case_id`
  - warning `missing_conversation_case_id_for_outbound_insert`
  - `result.success = true`

### T-13 Faltante de `phone_number_id`

- Objetivo:
  - confirmar que no haya fallback silencioso
- Workflows/nodos:
  - `OPS_Response_Executor`
  - `OPS_Response_Executor_SendWhatsApp`
- Preconditions:
  - `phone_number_id = null`
- Pasos:
  1. Ejecutar `Code - Normalize Executor Input`
  2. Ejecutar `Code - Validate Auto Reply Rules`
  3. Ejecutar `Code - Build Meta WhatsApp Payload`
- Esperado:
  - `missing_phone_number_id`
  - `send_prepared = false`
  - el HTTP no debe ejecutarse

## Evidencia a registrar por prueba

- [ ] Payload de entrada usado
- [ ] Salida del nodo validado
- [ ] Codigos de warning o bloqueo observados
- [ ] Query generada cuando aplique
- [ ] Estrategia de identidad usada
- [ ] Resultado esperado cumplido

## Criterio de aprobacion del sprint

- [ ] Ningun update de caso depende de `wa_id` solo
- [ ] Ningun envio usa fallback silencioso de `phone_number_id`
- [ ] Toda respuesta bloqueada por `manual_reply`, `suppress_auto_reply` o ventana cerrada queda explicitamente auditada
- [ ] Todo outbound con `conversation_case_id` disponible lo inserta en `n8n_conversation_messages`
- [ ] Los cierres sin source queue requerida no reportan fallo falso
- [ ] `suppress_mail = true` evita notificacion interna de forma determinista
