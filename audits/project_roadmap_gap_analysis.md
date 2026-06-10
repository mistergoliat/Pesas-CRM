# Roadmap y análisis de flancos PesasChile AI/CRM

## 1. Diagnóstico estratégico

Estado estimado actual: `sistema productivo parcial`, con varias piezas de `MVP operativo`.

Por qué:

- Ya existe ingesta real de WhatsApp con `WA_00_Webhook_Master`.
- Ya existe resolución de contexto con `WA_01_Context_Resolver`.
- Ya existe enrutamiento con `AI Orchestrator - Router Master2`.
- Ya existen agentes especializados de ventas, SAC, postventa, campañas, knowledge y mailing.
- Ya existe ejecución de respuesta, handoff humano, cierre de casos y dashboards del HUB.
- Ya existe operación humana vía `HUB - Cases List`, `HUB - Case Detail`, `HUB - Case Reply`, `HUB - Case Reopen`, `HUB - Case Close`.

Por qué todavía no parece un sistema escalable:

- No se observa una fuente de verdad única para identidad de cliente y caso.
- Hay reglas distribuidas entre Router, agentes, ResponsePolicy, Executor, HUB y módulos legacy.
- No se observa staging, regression testing, prompt registry, rollback formal ni control de costos IA.
- La observabilidad actual es funcional para la operación, pero no para ingeniería de fiabilidad.
- Hay módulos verticales legacy (`Módulo Armados - Productivo`, `Módulo Mantenciones - Beta`) que conviven con el core conversacional nuevo.

Qué falta para pasar al siguiente nivel:

1. Pasar de `productivo parcial` a `sistema escalable`:
   - contratos de datos estables
   - identidad unificada de cliente/caso
   - observabilidad por workflow/agente
   - hardening de cierres, envíos y dedupe
   - separación clara entre core conversacional y módulos verticales

2. Pasar de `sistema escalable` a `sistema gobernado`:
   - staging real
   - pruebas automáticas
   - versionado y rollback de prompts/reglas
   - control de costos por conversación/agente
   - políticas de seguridad y datos personales

Supuesto importante:

- Este diagnóstico usa solo workflows exportados y snapshots locales. No confirma calidad real de datos, estabilidad de credenciales ni cobertura de casos en producción.

## 2. Mapa de capacidades actuales

| capacidad | estado | workflows relacionados | madurez estimada | brecha principal | próximo paso recomendado |
|---|---|---|---|---|---|
| Ingesta WhatsApp | existe | `WA_00_Webhook_Master`, módulos legacy | media | lógica duplicada entre core y módulos verticales | consolidar canal inbound en un solo contrato |
| Context resolution | existe | `WA_01_Context_Resolver`, tools de context | media | resolución de caso demasiado dependiente de `wa_id` | endurecer identidad de caso |
| Routing/orchestration | existe | `AI Orchestrator - Router Master2` | media | reglas repartidas con agentes y policy | centralizar decisiones maestras |
| Agentes IA | existe | Sales, SAC, Postventa, Campaign, Mailing, Knowledge, ResponsePolicy | media | falta gobierno de prompts y contratos uniformes | normalizar inputs/outputs y versionado |
| Response execution | existe | `OPS_Response_Executor`, `OPS_Response_Executor_SendWhatsApp` | media-baja | todavía hay hardcodes y trazabilidad incompleta | eliminar hardcodes y preservar `conversation_case_id` |
| Handoff humano | existe | `OPS_Handoff_Manager`, HUB Reply/Reopen/Close | media | lookup de caso ambiguo y falta de SLA/asignación | añadir ownership y colas formales |
| Case management | existe | Handoff, Case Closer, HUB Cases | media | caso no parece modelado como entidad plenamente tipada | fortalecer modelo de caso |
| HUB operativo | existe | `HUB - Cases List`, `Detail`, `Reply`, `Reopen`, `Close` | media-alta | faltan asignación, notas internas, SLA y auditoría de operador | evolucionar HUB a consola operativa real |
| Campañas | parcial | `AI_AGENT_Campaign`, `Módulo Armados - Productivo`, `Módulo Mantenciones - Beta`, `Módulo Campañas - CONSTRUCCIÓN` | media-baja | conviven enfoques nuevos y legacy | unificar campaign engine con reglas y segmentos |
| Mailing | parcial | `AI_AGENT_Mailing` | baja | no se ve integración fuerte con journey o segmentación | definir casos de uso y pipeline de mailing |
| Analytics/dashboard | existe | `HUB - Dashboard Home`, `HUB - Dashboard Analytics` | media | faltan métricas de ingeniería y costo | ampliar a observabilidad operacional y económica |
| Knowledge/RAG | parcial | `AI_AGENT_Knowledge` | baja | no se ve corpus, indexado ni governance documental | construir base documental antes de RAG serio |
| Postventa | existe | Postventa agent, Handoff, Case Closer, módulos armados/mantenciones | media | arquitectura partida entre core y verticales | extraer reglas comunes y contrato único |
| Ventas | existe | Sales agent, Router, tools de contexto | media | falta customer master y toolchain comercial más rica | enriquecer contexto comercial y scoring |
| SAC | existe | SAC agent, Handoff, HUB | media | ownership humano y política de escalamiento aún livianos | formalizar operación humana |
| Auditoría | parcial | `field_usage_report.md`, `conversational_flow_audit.md`, scripts locales | media | auditoría no integrada al ciclo de cambios | automatizar snapshot + diff + alertas |
| Seguridad | parcial | sanitización local, HUB con tokens de caso | baja-media | no se ve gobierno completo de secretos/PII/staging | definir baseline de seguridad operacional |
| Observabilidad | parcial | dashboards HUB, manual actions, estados de ventana | baja-media | faltan errores por workflow/agente y trazas de bloqueo | instrumentar métricas y eventos de sistema |
| Cost control | ausente | no visible en workflows | baja | no se observan tokens, gasto ni límites | medir costo por agente y conversación |
| QA/testing | ausente | no visible en workflows | baja | no hay simulador ni fixtures ni regresión | crear harness de pruebas conversacionales |
| Feedback loop | ausente | no visible en workflows | baja | no se conectan respuestas humanas con mejora de prompts | registrar correcciones y outcome |
| Memory/segundo cerebro | parcial | `WA_01_Context_Resolver`, tools de history/context | baja-media | memoria es historial operativo, no memoria de largo plazo | separar memoria operacional de conocimiento |
| Data warehouse / customer master | parcial | vistas HUB, context tools, detalle Prestashop | baja-media | identidad dispersa entre `wa_id`, `id_customer`, `id_order`, email | diseñar customer master y event model |

## 3. Flancos no abordados

### 3.1 Seguridad y permisos

Estado observado: parcial.

Señales:

- El proyecto local sí sanitiza snapshots y oculta API keys.
- En workflows exportados no se ven credenciales reales, pero eso no prueba gobierno completo.
- El HUB expone PII operacional por diseño; eso exige reglas de acceso y auditoría.
- No se ve separación explícita entre producción y staging.

Brechas:

- política de scopes por agente
- inventario de secretos y rotación
- masking de logs sensibles en producción
- roles de operador/administrador/supervisor
- sanitización estándar del lado n8n, no solo del auditor local

### 3.2 Observabilidad

Estado observado: parcial.

Lo que sí existe:

- KPIs de casos
- ventanas WhatsApp abiertas/cerradas
- acciones manuales del HUB
- dashboards por área y servicio

Lo que falta:

- errores por workflow
- errores por agente
- tasa de parse error por LLM
- volumen de `allowed_to_send = false`
- volumen de `blocked = true`
- tasa de deduplicados
- latencia por etapa
- costo por conversación
- porcentaje de reroute, handoff, reply, close

### 3.3 QA y testing

Estado observado: ausente.

No se observan:

- casos de prueba formales
- simulador conversacional
- regression suite
- fixtures de clientes, órdenes y casos
- dataset de prompts esperados
- validación automática de outputs JSON antes de promover cambios

### 3.4 Gobierno de prompts

Estado observado: ausente o muy débil.

Señales:

- Cada agente construye su prompt dentro del workflow.
- No se ve registry, changelog, rollback ni criterios de aprobación.

Brechas:

- versionado formal de prompts
- separación entre reglas system, policy, negocio y tone
- diff y aprobación de cambios
- catálogo de prompts por agente y versión

### 3.5 Gestión de conocimiento

Estado observado: parcial.

Lo que sí existe:

- documentación local del auditor
- workflows con nombres razonables
- tools de contexto reutilizables

Lo que falta:

- README vivo del sistema conversacional
- diagrama de arquitectura
- memoria de decisiones
- data dictionary de tablas/vistas
- mapa de dependencia entre workflows
- documentación de tools AI y contratos

### 3.6 Cost control IA

Estado observado: ausente.

Señales:

- Se insertan `n8n_agent_runs`, pero no se ve control de tokens ni gasto.
- No se observa estrategia de modelos baratos, caché ni alertas.

Brechas:

- costo por agente
- costo por conversación
- top clientes caros
- resumen de contexto para abaratar history
- límites diarios y por campaña

### 3.7 Data model / Customer Master

Estado observado: parcial.

Señales:

- Existen `wa_id`, `id_customer`, `id_order`, `invoice_number`, `source_table`, `source_id`.
- El HUB ya usa una vista `n8n_vw_hub_cases`.
- Hay detalle Prestashop y colas operacionales.

Brecha principal:

- no se ve un master único de cliente ni una identidad canónica versionada

### 3.8 Campañas y growth

Estado observado: parcial.

Lo que sí existe:

- campañas verticales de armados y mantenciones
- `AI_AGENT_Campaign`
- tool de campaign context

Lo que falta:

- segmentación unificada
- journeys por comportamiento
- winback, cross-sell, up-sell y recompra sobre customer master
- medición de conversión y valor

### 3.9 Operación humana

Estado observado: parcial.

Lo que sí existe:

- bandeja de casos
- reply manual
- reopen template
- cierre manual

Lo que falta:

- `assigned_to`
- SLA por estado
- colas por equipo/responsable
- notas internas
- bitácora de operador
- productividad/calidad por operador

### 3.10 Arquitectura técnica

Estado observado: media-baja.

Señales:

- Hay capa core nueva razonable.
- Convive con workflows legacy grandes.
- El auditor local ya puede hacer snapshot.

Lo que falta:

- staging formal
- naming governance global
- versionado/despliegue
- rollback de workflows
- reducción de lógica duplicada
- inventario de ramas muertas
- catálogo de dependencias entre workflows

## 4. Riesgos estructurales

| riesgo | severidad | señal observada | impacto si escala | mitigación recomendada |
|---|---|---|---|---|
| Acoplamiento alto entre workflows | alta | Router, agentes, policy, executor y HUB se condicionan mutuamente | cambios pequeños rompen múltiples capas | contratos estables y ownership por capa |
| Reglas duplicadas | alta | interpretación y bloqueo repartidos entre Router, Postventa, ResponsePolicy y Executor | respuestas inconsistentes y deuda creciente | mover reglas a una sola fuente de verdad |
| Falta de fuente de verdad de caso | alta | muchos lookups por `wa_id`, no por identidad fuerte | updates/cierres sobre caso incorrecto | reforzar `case_id`, `active_case_key`, `source_*` |
| Falta de fuente de verdad de cliente | alta | identidad dispersa entre `wa_id`, email, `id_customer`, `id_order` | segmentación mala y contexto incompleto | crear customer master |
| Prompts contradictorios | media-alta | Router y Postventa resuelven ambigüedad con semántica repartida | deriva errónea y comportamiento no determinista | prompt governance y tests |
| Campos críticos no tipados | alta | JSON libres y múltiples fallbacks | pérdida silenciosa de datos | validadores de contrato por borde |
| n8n usado como backend completo | media-alta | UI HUB, lógica de negocio, policy, routing y SQL en workflows | mantenimiento más lento y testing débil | extraer piezas críticas fuera de n8n en fases |
| Falta de staging | alta | no visible en exports | cambios arriesgados en producción | entorno espejo + snapshots + smoke tests |
| Falta de pruebas automáticas | alta | no visible harness de test | regresiones frecuentes | test runner con fixtures |
| Falta de control de costos | media-alta | agentes LLM sin métrica de costo | gasto opaco y escalamiento caro | medir tokens y aplicar límites |
| Límites débiles para agentes | media | prompts y guardrails existen, pero no hay política unificada | respuestas fuera de política | capa policy más contractual |
| Coexistencia core nuevo + módulos legacy | alta | armados/mantenciones tienen lógica propia enorme | Frankenstein operacional | roadmap de convergencia por dominio |

## 5. Arquitectura objetivo propuesta

### 1. Inbound layer

- responsabilidad: recibir eventos de WhatsApp y normalizarlos
- workflows actuales: `WA_00_Webhook_Master`, webhooks de módulos legacy
- quedarse en n8n: recepción webhook, normalización básica, persistencia inicial
- salir eventualmente de n8n: parser complejo, dedupe de eventos, gateway multicanal
- datos que debe producir: `input_event_canonical`, `conversation_message_id`, `ingest_meta`

### 2. Context layer

- responsabilidad: resolver cliente, caso, historial, origen comercial y estado operativo
- workflows actuales: `WA_01_Context_Resolver`, tools de context/history/campaign/routing
- quedarse en n8n: orquestación de lecturas
- salir eventualmente de n8n: motor de resolución de identidad/caso
- datos que debe producir: `customer_context`, `case_context`, `service_context`, `conversation_context`

### 3. Routing layer

- responsabilidad: decidir dominio, riesgo y destino
- workflows actuales: `AI Orchestrator - Router Master2`
- quedarse en n8n: coordinación inicial
- salir eventualmente de n8n: motor de reglas/routing versionado
- datos que debe producir: `routing_decision`, `switch_action`, `case_update_draft`

### 4. Agent layer

- responsabilidad: producir respuesta o acción especializada por dominio
- workflows actuales: Sales, SAC, Postventa, Campaign, Mailing, Knowledge
- quedarse en n8n: invocación y logging básico
- salir eventualmente de n8n: registry de prompts, evals y composición de tools
- datos que debe producir: `agent_decision`, `message_draft`, `tool_request`, `safety_flags`

### 5. Policy layer

- responsabilidad: decidir si se puede responder, callar, reroutear o deferir
- workflows actuales: `AI_AGENT_ResponsePolicy`
- quedarse en n8n: policy simple mientras madura
- salir eventualmente de n8n: policy engine común y testeable
- datos que debe producir: `policy_result`, `send_request`, `blocking_reason`

### 6. Execution layer

- responsabilidad: enviar mensajes y registrar outbound
- workflows actuales: `OPS_Response_Executor`, `OPS_Response_Executor_SendWhatsApp`, HUB Reply/Reopen
- quedarse en n8n: conectores a WhatsApp y updates simples
- salir eventualmente de n8n: adaptador de canal reusable y auditable
- datos que debe producir: `outbound_message_record`, `delivery_request`, `execution_audit`

### 7. Case management layer

- responsabilidad: abrir, actualizar, cerrar, reabrir y vincular casos
- workflows actuales: `OPS_Handoff_Manager`, `OPS_Case_Closer`, HUB Case Close/Reopen
- quedarse en n8n: coordinación mientras el modelo de datos se estabiliza
- salir eventualmente de n8n: servicio de casos con invariantes fuertes
- datos que debe producir: `case_state_change`, `case_identity`, `case_audit`

### 8. Human operations layer

- responsabilidad: bandejas, respuesta humana, reapertura, cierre y seguimiento
- workflows actuales: HUB Cases, Detail, Reply, Reopen, Close, dashboards
- quedarse en n8n: prototipo operativo del HUB
- salir eventualmente de n8n: UI y backend de operaciones más robustos
- datos que debe producir: `operator_action`, `assignment`, `sla_state`, `manual_reply_event`

### 9. Analytics layer

- responsabilidad: medir operación, performance, funnel y calidad
- workflows actuales: HUB Dashboard Home, HUB Dashboard Analytics
- quedarse en n8n: dashboards tácticos iniciales
- salir eventualmente de n8n: warehouse + BI + alerting
- datos que debe producir: `daily_metrics`, `agent_metrics`, `human_metrics`, `growth_metrics`

### 10. Knowledge/memory layer

- responsabilidad: conocimiento empresarial y memoria resumida reutilizable
- workflows actuales: `AI_AGENT_Knowledge`, tools de history/context
- quedarse en n8n: orchestration mínima
- salir eventualmente de n8n: repositorio documental, embeddings, summaries, memory store
- datos que debe producir: `knowledge_context`, `conversation_summary`, `customer_memory`

### 11. Governance/security layer

- responsabilidad: secretos, permisos, versiones, pruebas, costos y auditoría
- workflows actuales: no aparece como capa dedicada
- quedarse en n8n: lo mínimo
- salir eventualmente de n8n: pipeline de despliegue, prompt registry, observability stack
- datos que debe producir: `deploy_audit`, `prompt_version`, `cost_metrics`, `security_events`

## 6. Contratos de datos recomendados

### Webhook Master -> Context Resolver

- campos obligatorios:
  - `input_event.event_type`
  - `input_event.channel`
  - `input_event.wa_id`
  - `input_event.phone_number_id`
  - `input_event.provider_message_id`
  - `input_event.message_type`
  - `input_event.message_text`
  - `input_event.received_at`
- opcionales:
  - `contact_name`
  - `context_message_id`
  - `conversation_message_id`
  - `raw`
- validaciones:
  - `wa_id` y `phone_number_id` no vacíos
  - `message_text` requerido si `message_type = text`
- fallback:
  - si falta `contact_name`, usar `""`
- errores que deben bloquear:
  - falta `wa_id`
  - falta `provider_message_id`
  - payload no WhatsApp si este flujo es exclusivo

### Context Resolver -> Router Master

- campos obligatorios:
  - `input_event`
  - `customer_context`
  - `case_context`
  - `service_context`
  - `conversation_context`
- opcionales:
  - `business_context`
  - `risk_flags`
  - `resolver_meta`
- validaciones:
  - `input_event.wa_id` consistente
  - `case_context.case_id` o señal explícita de ausencia
  - `service_context.service_code` o `dominant_service`
- fallback:
  - si no hay caso activo, declarar `case_context = { exists: false }`
- bloqueos:
  - `input_event` inválido
  - historial corrupto o tipo inesperado

### Router Master -> Agente

- campos obligatorios:
  - `input_event`
  - `customer_context`
  - `case_context`
  - `service_context`
  - `routing_context`
- opcionales:
  - `business_context`
  - `conversation_context`
  - `risk_flags`
  - `orchestrator_decision`
- validaciones:
  - `classification.target_agent` válido
  - `case_update` con `department`, `service_code`, `case_type`
- fallback:
  - si no hay target válido, enviar a handoff seguro
- bloqueos:
  - target no reconocido
  - contradicción severa entre `action_type` y `target_agent`

### Agente -> ResponsePolicy

- campos obligatorios:
  - `agent`
  - `decision`
  - `message`
  - `case_update`
  - `input_event`
- opcionales:
  - `tool_request`
  - `events`
  - `next_steps`
  - `safety`
- validaciones:
  - `decision.action_type` dentro de catálogo
  - si `reply`, `message.text` no vacío
  - si `requires_human = true`, marcarlo explícitamente
- fallback:
  - convertir a `handoff_to_human` si la salida es inválida
- bloqueos:
  - JSON inválido del agente
  - action type desconocido

### ResponsePolicy -> Response Executor

- campos obligatorios:
  - `decision.action_type`
  - `decision.allowed_to_auto_reply`
  - `message.text`
  - `input_event.wa_id`
  - `input_event.phone_number_id`
- opcionales:
  - `send_request`
  - `final_case`
  - `handoff_context`
  - `response_policy_result`
- validaciones:
  - solo `reply` o `no_action` si la capa sigue siendo policy pura
  - `allowed_to_send` consistente con el texto
- fallback:
  - `no_action`
- bloqueos:
  - `manual_reply` activo
  - `requires_human = true` sin excepción explícita
  - falta `wa_id`

### Response Executor -> Send WhatsApp

- campos obligatorios:
  - `send_request.send_prepared`
  - `send_request.recipient_phone`
  - `send_request.phone_number_id`
  - `send_request.text`
- opcionales:
  - `conversation_case_id`
  - `service_code`
  - `source_table`
  - `source_id`
  - `id_order`
  - `id_customer`
- validaciones:
  - `recipient_phone` normalizado
  - `phone_number_id` dinámico válido
  - `text` <= 4000
- fallback:
  - bloquear envío, no completar con hardcode
- bloqueos:
  - falta `recipient_phone`
  - falta `phone_number_id`
  - `send_prepared = false`

### Handoff Manager -> HUB

- campos obligatorios:
  - `case_id`
  - `case_view_token`
  - `wa_id`
  - `department`
  - `status`
  - `service_code`
- opcionales:
  - `id_order`
  - `id_customer`
  - `invoice_number`
  - `source_table`
  - `source_id`
- validaciones:
  - token único
  - `status = human_required` o estado equivalente
- fallback:
  - no mostrar acciones si el caso está incompleto
- bloqueos:
  - falta `case_id`
  - falta token de acceso de caso

### Case Closer -> DB/source queues

- campos obligatorios:
  - `case_id` o `active_case_key` o combinación alternativa fuerte
  - `close_reason`
  - `final_action`
- opcionales:
  - `source_table`
  - `source_id`
  - `id_order`
  - `conversation_message_id`
  - `provider_message_id`
- validaciones:
  - no cerrar sin identidad suficiente
  - no marcar error si no hay `source_table` y eso es esperado
- fallback:
  - cerrar solo conversación si no hay cola fuente aplicable
- bloqueos:
  - identidad insuficiente del caso

## 7. Roadmap por fases

### Fase 0 - Estabilización

- objetivo:
  - dejar de perder campos, duplicar mensajes y cerrar casos incorrectamente
- entregables:
  - preservación de `conversation_case_id` outbound
  - eliminación de updates por `wa_id` solamente en sender
  - fix de cierre `ok=true` para rama sin source queue
  - URL Meta dinámica por `phone_number_id`
  - guardrails para `manual_reply`, `suppress_auto_reply`, `whatsapp_window_open`
- workflows impactados:
  - `OPS_Response_Executor`
  - `OPS_Response_Executor_SendWhatsApp`
  - `OPS_Case_Closer`
  - `OPS_Handoff_Manager`
  - `WA_01_Context_Resolver`
- tablas impactadas:
  - `n8n_conversation_cases`
  - `n8n_conversation_messages`
  - `n8n_postventa_queue`
  - `n8n_mantenciones_cardio_queue`
- prioridad: crítica
- dependencia previa: ninguna
- criterio de done:
  - no más inserts outbound sin `conversation_case_id`
  - no más updates de caso ambiguos en sender
  - casos sin source queue no reportan fallo falso

### Fase 1 - Observabilidad y control

- objetivo:
  - saber qué pasa, cuánto cuesta y dónde falla
- entregables:
  - tabla/event stream de auditoría por conversación
  - métricas de `allowed_to_send=false`, `blocked=true`, handoff, close, duplicate
  - dashboard de errores por workflow/agente
  - logging de parse errors y fallas HTTP
- workflows impactados:
  - Router
  - agentes
  - ResponsePolicy
  - Executor
  - HUB dashboards
- tablas impactadas:
  - `n8n_agent_runs`
  - nueva tabla `n8n_conversation_events` o equivalente
  - vistas analíticas
- prioridad: alta
- dependencia previa: Fase 0
- criterio de done:
  - métricas operativas visibles diariamente
  - top 10 causas de bloqueo y error disponibles

### Fase 2 - QA y versionamiento

- objetivo:
  - evitar que cada cambio rompa lo anterior
- entregables:
  - fixtures de conversaciones
  - regression pack de mensajes ambiguos
  - validación de contratos JSON
  - changelog de prompts
  - snapshots comparables por versión
- workflows impactados:
  - todos los agentes
  - Router
  - ResponsePolicy
- tablas impactadas:
  - opcional tabla de `prompt_versions`
  - repositorio de fixtures
- prioridad: alta
- dependencia previa: Fase 1
- criterio de done:
  - cualquier cambio relevante corre suite de regresión antes de promoción

### Fase 3 - Customer Master

- objetivo:
  - unificar identidad y contexto cliente
- entregables:
  - entidad cliente canónica
  - resolución de identidad por `wa_id`, email, `id_customer`, `id_order`
  - summary de historial comercial y conversacional
  - reglas de merge y precedencia
- workflows impactados:
  - Context Resolver
  - tools de customer context
  - HUB detail
  - Campaign/Mailing
- tablas impactadas:
  - nueva tabla `customer_master`
  - tablas puente de identidad
  - vistas de enriquecimiento
- prioridad: alta
- dependencia previa: Fase 1 y Fase 2
- criterio de done:
  - un mismo cliente se resuelve de forma consistente en todos los flujos

### Fase 4 - Campañas inteligentes

- objetivo:
  - usar datos para vender más sin spam
- entregables:
  - segmentación por comportamiento
  - journeys de recompra, postventa, winback y cross-sell
  - suppression rules y frequency cap
  - medición de performance por campaña
- workflows impactados:
  - `AI_AGENT_Campaign`
  - `AI_AGENT_Mailing`
  - módulos de armados/mantenciones
  - tools de campaign context
- tablas impactadas:
  - segmentos
  - campañas
  - audiencias
  - outcomes
- prioridad: media-alta
- dependencia previa: Customer Master
- criterio de done:
  - cada campaña se ejecuta contra segmentos confiables y medibles

### Fase 5 - Agentes especializados maduros

- objetivo:
  - agentes con tools, memoria, evaluación y límites
- entregables:
  - tool registry usable por agente
  - prompt registry
  - memory resumida por conversación/cliente
  - política explícita de límites
  - scorecards de calidad por agente
- workflows impactados:
  - todos los agentes
  - Context Resolver
  - Router
  - ResponsePolicy
- tablas impactadas:
  - `n8n_agent_runs`
  - nuevas tablas de eval/memory/prompt version
- prioridad: media
- dependencia previa: Fases 1 a 4
- criterio de done:
  - agentes se pueden comparar, limitar y revertir con evidencia

### Fase 6 - Escalabilidad operativa

- objetivo:
  - SLA, operadores, reporting, costos, seguridad y gobernanza
- entregables:
  - asignación y ownership
  - SLA y escalamientos
  - reporting por operador
  - costos por flujo/agente/campaña
  - staging y release process
  - baseline de seguridad y auditoría
- workflows impactados:
  - HUB
  - Handoff
  - dashboards
  - capa de gobierno fuera de n8n
- tablas impactadas:
  - casos
  - operadores
  - SLA
  - costos
  - seguridad/auditoría
- prioridad: media
- dependencia previa: fases anteriores
- criterio de done:
  - operación escalable con métricas y ownership formal

## 8. Backlog priorizado

### P0 estabilidad

| ID | título | área | severidad/valor | esfuerzo | dependencia | descripción | criterio de aceptación |
|---|---|---|---|---|---|---|---|
| P0-01 | Preservar `conversation_case_id` outbound | case management | crítico | bajo | ninguna | insertar `conversation_case_id` en mensajes outbound | todo outbound queda asociado a caso |
| P0-02 | Quitar update de caso por `wa_id` solo | execution | crítico | medio | ninguna | usar identidad fuerte en sender | sender no actualiza caso equivocado |
| P0-03 | Corregir falso fallo en `OPS_Case_Closer` | case management | crítico | bajo | ninguna | tratar rama sin source queue como válida | cierres correctos reportan `ok=true` |
| P0-04 | Reemplazar URL Meta hardcodeada | execution | crítico | bajo | ninguna | construir URL por `phone_number_id` | el emisor real coincide con payload |
| P0-05 | Bloquear reply tras `manual_reply` | policy/execution | crítico | medio | ninguna | validar ownership humano también en executor | no sale reply automático luego de manual reply |
| P0-06 | Eliminar hardcodes de `phone_number_id` | execution | alto valor | medio | P0-04 | usar resolución única del emisor | no quedan defaults silenciosos en sender/executor |

### P1 operación

| ID | título | área | severidad/valor | esfuerzo | dependencia | descripción | criterio de aceptación |
|---|---|---|---|---|---|---|---|
| P1-01 | Instrumentar bloqueos y errores | observabilidad | alto | medio | P0 | registrar `blocked`, `allowed_to_send=false`, parse errors y fallas HTTP | dashboard diario con top causas |
| P1-02 | Dashboard de salud por workflow/agente | observabilidad | alto | medio | P1-01 | mostrar volumen, error rate y latencia | se detectan regresiones el mismo día |
| P1-03 | Respetar `suppress_mail` en Handoff | operación humana | alto | bajo | P0 | veto duro de notificación interna cuando corresponda | no salen mails tras cierres/rechazos suprimidos |
| P1-04 | Formalizar ownership de caso | operación humana | alto | medio | P0 | agregar `assigned_to`, estados y reglas básicas | cada caso puede tener responsable visible |
| P1-05 | Medir manual replies y reaperturas por operador | HUB/analytics | medio-alto | medio | P1-04 | ligar acciones humanas a operador | reportes por operador disponibles |

### P2 crecimiento

| ID | título | área | severidad/valor | esfuerzo | dependencia | descripción | criterio de aceptación |
|---|---|---|---|---|---|---|---|
| P2-01 | Crear customer master mínimo | datos | muy alto | alto | P1 | unificar identidad cliente | resolución consistente entre canales y tablas |
| P2-02 | Consolidar campaign context | growth | alto | medio | P2-01 | unificar reglas de campaña y suppressions | campañas usan segmentación coherente |
| P2-03 | Diseñar journeys de recompra y winback | growth | alto | medio | P2-01 | activar ventas sin spam | journeys con medición de conversión |
| P2-04 | Enriquecer Sales con contexto comercial | ventas | medio-alto | medio | P2-01 | usar historial de compra/segmento | respuestas comerciales más útiles |
| P2-05 | Base documental para Knowledge | knowledge | medio | medio | P1 | documentar reglas, productos y operaciones | Knowledge deja de depender solo de prompt |

### P3 arquitectura

| ID | título | área | severidad/valor | esfuerzo | dependencia | descripción | criterio de aceptación |
|---|---|---|---|---|---|---|---|
| P3-01 | Definir contratos JSON por capa | arquitectura | alto | medio | P0 | esquema mínimo entre workflows | validadores activos en bordes críticos |
| P3-02 | Prompt registry y changelog | gobierno | alto | medio | P1 | versionar prompts y reglas | cada cambio queda trazable y reversible |
| P3-03 | Reducir duplicación entre Router y agentes | arquitectura | alto | alto | P3-01 | mover reglas compartidas a librería/regla central | baja el número de decisiones redundantes |
| P3-04 | Plan de convergencia módulos legacy -> core | arquitectura | alto | alto | P0 | reducir coexistencia Frankenstein | roadmap de retiro/control de verticales aprobado |
| P3-05 | Staging y release process | gobernanza | alto | alto | P1 | separar prueba y producción | ningún cambio va directo sin smoke test |

### P4 experimentos

| ID | título | área | severidad/valor | esfuerzo | dependencia | descripción | criterio de aceptación |
|---|---|---|---|---|---|---|---|
| P4-01 | Resumen conversacional incremental | cost/memory | medio | medio | P1 | abaratar history larga | baja costo promedio sin perder calidad |
| P4-02 | Reroute inteligente desde ResponsePolicy | policy | medio | medio | P3-01 | convertir `route_hint` en acción real | reroutes medibles y seguros |
| P4-03 | Score de probabilidad de compra | growth | medio | medio | P2-01 | priorizar leads conversacionales | score usable en ventas/campañas |
| P4-04 | Caché de contexto por conversación | cost/performance | medio | medio | P1 | reducir lecturas repetidas y tokens | menor latencia y costo |

## 9. Qué NO hacer todavía

- ML/DL propio
  - No hay todavía dataset gobernado, customer master ni eval framework. Sería prematuro.

- Agente autoregresivo que se auto-modifique
  - Sin contracts, testing y rollback, es una mala idea operacional.

- Escritura autónoma amplia en producción
  - Primero hay que estabilizar identidad de caso, ownership y observabilidad.

- Campañas hipercomplejas sin customer master
  - Solo amplifican ruido, spam y segmentación mala.

- Dashboard avanzado sin datos confiables
  - Primero hay que estabilizar eventos y definiciones métricas.

- RAG complejo sin documentación base
  - La carencia hoy es documental y de gobierno, no de embeddings.

- Optimización fina de costos antes de medir
  - Sin baseline de gasto, optimizar es adivinar.

- Multiagente sofisticado sin contratos de datos
  - Solo agrega acoplamiento y más puntos de falla.

## 10. Decisión ejecutiva recomendada

### Próximos 3 días

- Corregir H-01 a H-04 del informe técnico:
  - `conversation_case_id` outbound
  - update de caso no ambiguo
  - sender sin URL Meta fija
  - `OPS_Case_Closer` sin falso fallo
- Agregar bloqueo explícito para `manual_reply`, `suppress_auto_reply`, `whatsapp_window_open`
- Publicar un contrato mínimo escrito para:
  - Router -> agente
  - agente -> policy
  - policy -> executor

### Próximos 7 días

- Crear observabilidad mínima:
  - tabla/evento de bloqueo/error
  - tablero de replies, handoffs, closes, duplicates, parse errors
- Agregar regression pack de mensajes críticos:
  - `si`
  - `ok`
  - `me interesa`
  - `no gracias`
  - `cuanto sale`
- Definir ownership de caso:
  - responsable
  - estado
  - motivo de cierre

### Próximos 30 días

- Diseñar y empezar customer master mínimo
- Formalizar prompt registry + changelog + rollback
- Plan de convergencia de módulos armados/mantenciones con el core conversacional
- Expandir dashboards a métricas de salud y productividad humana

### Próximos 90 días

- Staging real y release process
- Customer master usable por ventas, postventa, campañas y HUB
- Campaign engine unificado con suppression rules
- Métricas de costo por agente y conversación
- Arquitectura con capas y contratos suficientemente maduras para extraer fuera de n8n lo que ya no convenga dejar ahí

Decisión práctica:

No hace falta más “inteligencia” ahora. Hace falta más estructura. El mayor retorno inmediato está en estabilizar identidad, trazabilidad, observabilidad y operación humana antes de abrir más frentes de campañas, RAG o multiagente.
