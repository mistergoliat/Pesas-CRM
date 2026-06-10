# Patch plan WA_01_Context_Resolver — identidad fuerte

## 1. Diagnóstico del workflow actual

`WA_01_Context_Resolver` hoy cumple tres funciones mezcladas:

1. normaliza el inbound
2. busca contexto conversacional y operacional
3. construye el payload final para Router y agentes

El problema estructural es que la resolución de caso sigue centrada en `wa_id`:

- `MySQL - Get Active Case` busca por `wa_id`
- `MySQL - Get Recent Messages` busca por `wa_id`
- `MySQL - Get Recent Cases` busca por `wa_id`
- `MySQL - Get Recent Outbound Operational Template` busca por `wa_id`

Eso contradice el diseño nuevo de identidad:

- `conversation_case_id` sigue siendo la identidad primaria
- `customer_key` identifica al cliente
- `case_scope_key` identifica el alcance operativo
- `case_thread_key` identifica el hilo conversacional
- `lifecycle_status` separa ciclo de vida real de `status`

Estado actual del resolver:

- detecta bien `context_message_id`
- ya aprovecha `MySQL - Get Template Reply Context`
- construye `service_context` útil desde plantillas y colas
- pero termina armando `case_context` desde un `activeCase` obtenido por teléfono

Resultado:

- puede mezclar armado, mantención, SAC y ventas del mismo cliente
- puede tomar un caso abierto incorrecto solo por ser el último del número
- no devuelve identidad fuerte completa al downstream

## 2. Nodos actuales relevantes

### Entrada

- `When Executed by Another Workflow`
- `Code - Normalize Resolver Input`

### Nodos MySQL

- `MySQL - Get Current Inbound Message`
- `MySQL - Get Suppression`
- `MySQL - Get Active Case`
- `MySQL - Get Recent Messages`
- `MySQL - Get Recent Cases`
- `MySQL - Get Postventa Context`
- `MySQL - Get Mantenciones Context`
- `MySQL - Get Recent Agent Runs`
- `MySQL - Get Armados Context`
- `MySQL - Get Template Reply Context`
- `MySQL - Get Recent Outbound Operational Template`
- `MySQL - Get Armado Customer Detail`
- `MySQL - Get Mantenciones Customer Detail`

### Nodos Code

- `Code - Normalize Resolver Input`
- `Code - Prepare Customer Detail Lookup`
- `Code - Build Context Output`

### Dónde se usa cada identidad

- `wa_id`
  - `Get Current Inbound Message`
  - `Get Suppression`
  - `Get Active Case`
  - `Get Recent Messages`
  - `Get Recent Cases`
  - `Get Recent Agent Runs`
  - `Get Recent Outbound Operational Template`

- `active_case_key`
  - se lee en `Get Active Case`
  - se expone en `case_context`
  - no participa de la resolución principal

- `conversation_case_id`
  - existe en `Get Recent Messages`
  - existe en `Get Template Reply Context`
  - no domina la resolución del caso activo

- `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`
  - aparecen en `Get Active Case`, `Get Recent Messages`, `Get Recent Cases`
  - se construyen dentro de `service_context`
  - no son la base del lookup principal de caso

### Dónde se construye el output final

- `Code - Build Context Output`

### Dónde se construye `service_context`

- `Code - Build Context Output`
- usando:
  - `Get Template Reply Context`
  - `Get Recent Outbound Operational Template`
  - `Get Armados Context`
  - `Get Mantenciones Context`
  - customer detail de Prestashop

### Dónde se construye `case_context`

- `Code - Build Context Output`
- principalmente desde `activeCase`

## 3. Riesgos detectados

### Resolución de caso por `wa_id` solo

- `MySQL - Get Active Case` puede traer el caso equivocado si el cliente tiene más de uno abierto
- `Get Recent Cases` usa teléfono y luego `Code - Build Context Output` infiere riesgo/queja sobre un conjunto mezclado

### Mensajes recientes por teléfono y no por caso/hilo

- `Get Recent Messages` trae hasta 15 mensajes del número completo
- si existen dos casos activos o recientes, el historial mezcla ambos
- `manual_reply` y continuidad conversacional pueden evaluarse sobre un caso incorrecto

### Ignora identidad fuerte ya disponible

- si el inbound responde a un outbound con `conversation_case_id`, el workflow no usa eso como criterio dominante de resolución
- ignora `case_scope_key` porque aún no lo calcula
- no usa `source_table + source_id` como prioridad principal del caso
- no usa `id_order + service_code` como criterio de caso activo

### Mezcla de dominios operacionales

- armado y mantención comparten teléfono
- ventas y SAC pueden coexistir con postventa
- el caso “más reciente” por `wa_id` puede no corresponder al tema actual

### Riesgo de tomar un cerrado como activo indirecto

- `Get Active Case` excluye por `status`, pero no por `lifecycle_status`
- un caso migrado parcialmente podría tener `status` ambiguo y `lifecycle_status` claro

### Riesgo de `active_case_key` legacy incompatible

- el resolver todavía solo lo lee como dato informativo
- no distingue si el valor legacy fue generado por `wa_id|service_code|open`

### Riesgo de perder `phone_number_id`

- `Code - Normalize Resolver Input` solo lo deja en `raw.phone_number_id`
- el output final no lo expone de forma fuerte dentro de `case_context` o `resolver_identity`

### Riesgo de perder `customer_key`

- aún no se calcula
- downstream sigue recibiendo `id_customer` y `phone`, pero no una identidad canónica del cliente

## 4. Modelo de identidad esperado

El resolver debe separar cinco capas:

1. `customer identity`
   - `customer_key`

2. `case identity`
   - `conversation_case_id`
   - `case_id`

3. `scope identity`
   - `case_scope_key`

4. `thread identity`
   - `case_thread_key`

5. `lifecycle`
   - `lifecycle_status`

Jerarquía obligatoria de resolución:

1. `conversation_case_id` / `case_id` explícito desde input
2. inbound que responde a outbound con `conversation_case_id`
3. `source_table + source_id` con lifecycle activo
4. `id_order + service_code` con lifecycle activo
5. `case_scope_key` con lifecycle activo
6. `customer_key + service_code + case_topic + ventana temporal`
7. `wa_id` solo como fallback diagnóstico, nunca como criterio suficiente de caso

Taxonomía cerrada de `case_topic` para esta etapa:

- `consulta_general`
- `armado`
- `mantencion`
- `pedido`
- `despacho`
- `cotizacion`
- `pago`
- `garantia`
- `reclamo`
- `devolucion`
- `contacto_humano`

## 5. Nuevos campos a propagar

El output final del resolver debe incluir como mínimo:

- `conversation_case_id`
- `case_id`
- `customer_key`
- `case_scope_key`
- `case_thread_key`
- `case_topic`
- `lifecycle_status`
- `active_scope_key`
- `active_case_key`
- `identity_match_priority`
- `case_resolution_strategy`
- `messages_context_strategy`
- `source_table`
- `source_id`
- `id_order`
- `id_customer`
- `invoice_number`
- `service_code`
- `department`
- `manual_reply`
- `blocked`
- `phone_number_id`
- `whatsapp_window_open`

Campos recomendados adicionales:

- `resolved_from_context_message`
- `resolved_from_source_ref`
- `resolved_from_order_service`
- `resolved_from_scope_key`
- `resolved_from_customer_topic_window`

## 6. Cambios propuestos por nodo

### 6.1 `Code - Normalize Resolver Input`

Modificar para:

- capturar `case_id` / `conversation_case_id` explícito si ya viene del upstream
- propagar `phone_number_id` dentro de `input_event`
- capturar `service_code`, `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number` si ya vienen
- conservar normalización de teléfono igual que `OPS_Handoff_Manager`

### 6.2 `MySQL - Get Current Inbound Message`

Mantener el rol actual, pero ampliar selección si existen columnas útiles para:

- `conversation_case_id`
- `service_code`
- `source_table`
- `source_id`
- `id_order`
- `id_customer`
- `invoice_number`

Si `n8n_wa_inbound_messages` no tiene esas columnas, dejar nota explícita y no inventar join.

### 6.3 `MySQL - Get Template Reply Context`

Modificar para aprovechar el reply a outbound:

- mantener lookup por `context_message_id`
- devolver además:
  - `conversation_case_id`
  - `customer_key` si ya existe en mensaje
  - `case_scope_key` si ya existe en mensaje
  - `case_thread_key` si ya existe en mensaje
  - `case_topic` si ya existe en mensaje
  - `source_table`, `source_id`, `id_order`, `id_customer`, `invoice_number`

Si los campos nuevos no existen aún en `n8n_conversation_messages`, dejar el query en modo compatible y usar al menos `conversation_case_id`.

### 6.4 Nuevo nodo: `Code - Build Resolver Identity`

Insertar después de `MySQL - Get Template Reply Context` y antes de `MySQL - Get Active Case`.

Responsabilidad:

- construir `customer_key`
- construir `case_topic`
- construir `case_scope_key`
- construir `case_thread_key`
- construir `case_lookup`
- definir `window_hours`
- definir `resolution_inputs`

### 6.5 `MySQL - Get Active Case`

Reemplazar query actual por una query jerárquica:

- por `case_id`
- por `conversation_case_id` del outbound relacionado
- por `source_table + source_id`
- por `id_order + service_code`
- por `case_scope_key`
- por `customer_key + service_code + case_topic + ventana`

Debe:

- calcular `identity_match_priority`
- excluir cerrados por `lifecycle_status` con fallback a `status`
- no usar `wa_id` solo para resolver

### 6.6 `MySQL - Get Recent Messages`

Cambiar la estrategia:

1. `conversation_case_id`
2. `case_thread_key`
3. `case_scope_key`
4. fallback por `wa_id` solo para diagnóstico

La salida debe permitir exponer `messages_context_strategy`.

### 6.7 `MySQL - Get Recent Cases`

No hace falta rediseñarlo completo en esta etapa, pero sí recomendar:

- filtrar por `customer_key` si existe
- ordenar por `updated_at`
- incluir columnas nuevas

Uso: solo analítica de contexto y señales de riesgo, no resolución principal.

### 6.8 `Code - Prepare Customer Detail Lookup`

Mantener, pero preferir:

- `activeCase.id_order`
- luego `service_context.id_order`
- luego colas operacionales

No debe depender de `wa_id` para decidir detalle comercial.

### 6.9 `Code - Build Context Output`

Modificar para:

- propagar identidad fuerte completa
- definir `case_resolution_strategy`
- definir `messages_context_strategy`
- propagar `phone_number_id`
- calcular `manual_reply`
- calcular `blocked`
- calcular `whatsapp_window_open`
- mantener compatibilidad legacy con `active_case_key`

## 7. SQL completo propuesto para Get Active Case

Asume que existe el nuevo nodo `Code - Build Resolver Identity`.

```sql
SELECT
  id,
  active_case_key,
  customer_key,
  case_scope_key,
  case_thread_key,
  case_topic,
  lifecycle_status,
  opened_at,
  reopened_at,
  last_reopened_from_case_id,
  active_scope_key,
  wa_id,
  contact_name,
  phone_number_id,
  channel,
  platform,
  department,
  status,
  priority,
  service_code,
  case_origin_type,
  source_table,
  source_id,
  id_order,
  id_customer,
  invoice_number,
  first_message_id,
  last_message_id,
  first_intent,
  last_intent,
  final_action,
  requires_human,
  bot_replied,
  bot_replied_at,
  message_count,
  assigned_to,
  closed_by,
  closed_at,
  notification_sent,
  notification_sent_at,
  first_message_at,
  last_message_at,
  created_at,
  updated_at,
  case_view_token,
  CASE
    WHEN
      id = {{ $json.case_lookup?.explicit_case_id || "NULL" }}
      AND {{ $json.case_lookup?.explicit_case_id ? "1" : "0" }} = 1
    THEN 1
    WHEN
      id = {{ $json.case_lookup?.reply_context_case_id || "NULL" }}
      AND {{ $json.case_lookup?.reply_context_case_id ? "1" : "0" }} = 1
    THEN 2
    WHEN
      source_table = '{{ ($json.case_lookup?.source_table || "").replace(/'/g, "''") }}'
      AND source_id = {{ $json.case_lookup?.source_id || "NULL" }}
      AND {{ ($json.case_lookup?.source_table && $json.case_lookup?.source_id) ? "1" : "0" }} = 1
    THEN 3
    WHEN
      id_order = {{ $json.case_lookup?.id_order || "NULL" }}
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND {{ ($json.case_lookup?.id_order && $json.case_lookup?.service_code) ? "1" : "0" }} = 1
    THEN 4
    WHEN
      case_scope_key = '{{ ($json.case_lookup?.case_scope_key || "").replace(/'/g, "''") }}'
      AND {{ $json.case_lookup?.case_scope_key ? "1" : "0" }} = 1
    THEN 5
    WHEN
      customer_key = '{{ ($json.case_lookup?.customer_key || "").replace(/'/g, "''") }}'
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND case_topic = '{{ ($json.case_lookup?.case_topic || "").replace(/'/g, "''") }}'
      AND COALESCE(opened_at, last_message_at, updated_at, created_at) >= DATE_SUB(
        CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
        INTERVAL {{ $json.case_lookup?.window_hours || 72 }} HOUR
      )
      AND {{ ($json.case_lookup?.customer_key && $json.case_lookup?.service_code && $json.case_lookup?.case_topic) ? "1" : "0" }} = 1
    THEN 6
    ELSE 99
  END AS identity_match_priority
FROM n8n_conversation_cases
WHERE
  COALESCE(
    NULLIF(lifecycle_status, ''),
    CASE
      WHEN status IN ('human_required', 'waiting_human') THEN 'waiting_human'
      WHEN status IN ('pending', 'waiting_customer') THEN 'waiting_customer'
      WHEN status IN ('open', 'new') THEN 'active'
      WHEN status IN ('closed', 'resolved', 'resuelto', 'cerrado', 'rechazado', 'rejected') THEN 'closed'
      WHEN status = 'archived' THEN 'archived'
      ELSE 'active'
    END
  ) IN ('active', 'waiting_customer', 'waiting_human')
  AND (
    (
      id = {{ $json.case_lookup?.explicit_case_id || "NULL" }}
      AND {{ $json.case_lookup?.explicit_case_id ? "1" : "0" }} = 1
    )
    OR
    (
      id = {{ $json.case_lookup?.reply_context_case_id || "NULL" }}
      AND {{ $json.case_lookup?.reply_context_case_id ? "1" : "0" }} = 1
    )
    OR
    (
      source_table = '{{ ($json.case_lookup?.source_table || "").replace(/'/g, "''") }}'
      AND source_id = {{ $json.case_lookup?.source_id || "NULL" }}
      AND {{ ($json.case_lookup?.source_table && $json.case_lookup?.source_id) ? "1" : "0" }} = 1
    )
    OR
    (
      id_order = {{ $json.case_lookup?.id_order || "NULL" }}
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND {{ ($json.case_lookup?.id_order && $json.case_lookup?.service_code) ? "1" : "0" }} = 1
    )
    OR
    (
      case_scope_key = '{{ ($json.case_lookup?.case_scope_key || "").replace(/'/g, "''") }}'
      AND {{ $json.case_lookup?.case_scope_key ? "1" : "0" }} = 1
    )
    OR
    (
      customer_key = '{{ ($json.case_lookup?.customer_key || "").replace(/'/g, "''") }}'
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND case_topic = '{{ ($json.case_lookup?.case_topic || "").replace(/'/g, "''") }}'
      AND COALESCE(opened_at, last_message_at, updated_at, created_at) >= DATE_SUB(
        CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
        INTERVAL {{ $json.case_lookup?.window_hours || 72 }} HOUR
      )
      AND {{ ($json.case_lookup?.customer_key && $json.case_lookup?.service_code && $json.case_lookup?.case_topic) ? "1" : "0" }} = 1
    )
  )
ORDER BY
  identity_match_priority ASC,
  updated_at DESC,
  id DESC
LIMIT 1;
```

## 8. SQL completo propuesto para Get Recent Messages

La prioridad de contexto de mensajes debe usar el caso ya resuelto si existe.

```sql
SELECT
  id,
  customer_master_id,
  conversation_case_id,
  customer_key,
  case_scope_key,
  case_thread_key,
  case_topic,
  wa_id,
  contact_name,
  phone_number_id,
  channel,
  platform,
  direction,
  provider_message_id,
  context_message_id,
  related_provider_message_id,
  message_type,
  message_text,
  service_code,
  campaign_code,
  source_table,
  source_id,
  id_order,
  id_customer,
  invoice_number,
  intent,
  department,
  final_action,
  message_status,
  sent_at,
  delivered_at,
  read_at,
  failed_at,
  received_at,
  error_code,
  error_message,
  created_at,
  updated_at,
  CASE
    WHEN
      conversation_case_id = {{ $('MySQL - Get Active Case').item.json.id || "NULL" }}
      AND {{ $('MySQL - Get Active Case').item.json.id ? "1" : "0" }} = 1
    THEN 1
    WHEN
      case_thread_key = '{{ (($('MySQL - Get Active Case').item.json.case_thread_key || $json.case_lookup?.case_thread_key || "")).replace(/'/g, "''") }}'
      AND '{{ (($('MySQL - Get Active Case').item.json.case_thread_key || $json.case_lookup?.case_thread_key || "")).replace(/'/g, "''") }}' <> ''
    THEN 2
    WHEN
      case_scope_key = '{{ (($('MySQL - Get Active Case').item.json.case_scope_key || $json.case_lookup?.case_scope_key || "")).replace(/'/g, "''") }}'
      AND '{{ (($('MySQL - Get Active Case').item.json.case_scope_key || $json.case_lookup?.case_scope_key || "")).replace(/'/g, "''") }}' <> ''
    THEN 3
    WHEN
      wa_id = '{{ ($json.case_lookup?.wa_id || $("Code - Normalize Resolver Input").item.json.input_event.wa_id || "").replace(/'/g, "''") }}'
      AND '{{ ($json.case_lookup?.wa_id || $("Code - Normalize Resolver Input").item.json.input_event.wa_id || "").replace(/'/g, "''") }}' <> ''
    THEN 4
    ELSE 99
  END AS messages_context_priority
FROM n8n_conversation_messages
WHERE
  (
    (
      conversation_case_id = {{ $('MySQL - Get Active Case').item.json.id || "NULL" }}
      AND {{ $('MySQL - Get Active Case').item.json.id ? "1" : "0" }} = 1
    )
    OR
    (
      case_thread_key = '{{ (($('MySQL - Get Active Case').item.json.case_thread_key || $json.case_lookup?.case_thread_key || "")).replace(/'/g, "''") }}'
      AND '{{ (($('MySQL - Get Active Case').item.json.case_thread_key || $json.case_lookup?.case_thread_key || "")).replace(/'/g, "''") }}' <> ''
    )
    OR
    (
      case_scope_key = '{{ (($('MySQL - Get Active Case').item.json.case_scope_key || $json.case_lookup?.case_scope_key || "")).replace(/'/g, "''") }}'
      AND '{{ (($('MySQL - Get Active Case').item.json.case_scope_key || $json.case_lookup?.case_scope_key || "")).replace(/'/g, "''") }}' <> ''
    )
    OR
    (
      wa_id = '{{ ($json.case_lookup?.wa_id || $("Code - Normalize Resolver Input").item.json.input_event.wa_id || "").replace(/'/g, "''") }}'
      AND '{{ ($json.case_lookup?.wa_id || $("Code - Normalize Resolver Input").item.json.input_event.wa_id || "").replace(/'/g, "''") }}' <> ''
    )
  )
ORDER BY
  messages_context_priority ASC,
  COALESCE(received_at, sent_at, created_at) DESC,
  id DESC
LIMIT 25;
```

Observaciones:

- si `n8n_conversation_messages` aún no tiene `customer_key`, `case_scope_key`, `case_thread_key`, `case_topic`, esta query debe ajustarse en la fase de implementación real
- como patch plan, deja la intención clara y mantiene fallback diagnóstico por `wa_id`

## 9. Código completo propuesto para nodos Code nuevos o modificados

### 9.1 `Code - Normalize Resolver Input` propuesto

```javascript
const input = $json || {};

function cleanText(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function normalizeChilePhone(value) {
  let phone = cleanText(value).replace(/\D/g, "");

  if (!phone) return "";
  if (/^9\d{8}$/.test(phone)) return `56${phone}`;
  if (/^09\d{8}$/.test(phone)) return `56${phone.slice(1)}`;
  if (/^569\d{8}$/.test(phone)) return phone;
  if (/^56\d{9}$/.test(phone)) return phone;

  return phone;
}

function pickFirst(...values) {
  for (const value of values) {
    const v = cleanText(value);
    if (v) return v;
  }
  return "";
}

function pickFirstNumber(...values) {
  for (const value of values) {
    if (value === null || value === undefined || value === "") continue;
    const n = Number(value);
    if (Number.isFinite(n) && n > 0) return n;
  }
  return null;
}

const inputEvent = input.input_event || {};
const raw = input.raw || {};

const waId = normalizeChilePhone(
  pickFirst(
    inputEvent.wa_id,
    inputEvent.phone_normalized,
    raw.wa_id,
    raw.phone_normalized
  )
);

const phoneNormalized = normalizeChilePhone(
  pickFirst(
    inputEvent.phone_normalized,
    inputEvent.wa_id,
    raw.phone_normalized,
    raw.wa_id,
    waId
  )
);

return [
  {
    json: {
      input_event: {
        event_type: cleanText(inputEvent.event_type || "whatsapp_message"),
        channel: cleanText(inputEvent.channel || "whatsapp"),
        wa_id: waId,
        phone_normalized: phoneNormalized,
        message_text: cleanText(inputEvent.message_text),
        message_type: cleanText(inputEvent.message_type || "text"),
        provider_message_id: cleanText(inputEvent.provider_message_id),
        context_message_id: cleanText(inputEvent.context_message_id),
        received_at: cleanText(inputEvent.received_at),
        timestamp: cleanText(inputEvent.timestamp),
        phone_number_id: pickFirst(inputEvent.phone_number_id, raw.phone_number_id),
        conversation_case_id: pickFirstNumber(
          inputEvent.conversation_case_id,
          input.case_id,
          input.conversation_case_id,
          raw.case_id,
          raw.conversation_case_id
        ),
        case_id: pickFirstNumber(
          inputEvent.case_id,
          input.case_id,
          input.conversation_case_id,
          raw.case_id,
          raw.conversation_case_id
        ),
        service_code: pickFirst(
          inputEvent.service_code,
          input.service_code,
          raw.service_code
        ),
        source_table: pickFirst(
          inputEvent.source_table,
          input.source_table,
          raw.source_table
        ),
        source_id: pickFirstNumber(
          inputEvent.source_id,
          input.source_id,
          raw.source_id
        ),
        id_order: pickFirstNumber(
          inputEvent.id_order,
          input.id_order,
          raw.id_order
        ),
        id_customer: pickFirstNumber(
          inputEvent.id_customer,
          input.id_customer,
          raw.id_customer
        ),
        invoice_number: pickFirstNumber(
          inputEvent.invoice_number,
          input.invoice_number,
          raw.invoice_number
        )
      },
      raw: {
        phone_number_id: cleanText(raw.phone_number_id),
        display_phone_number: cleanText(raw.display_phone_number),
        contact_name: cleanText(raw.contact_name),
        email: cleanText(raw.email)
      },
      resolver_meta: {
        resolver_name: "WA_01_Context_Resolver",
        version: "0.4.0",
        started_at: new Date().toISOString()
      }
    }
  }
];
```

### 9.2 Nuevo nodo `Code - Build Resolver Identity`

```javascript
const normalized = $("Code - Normalize Resolver Input").item.json || {};

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function lower(value) {
  return clean(value).toLowerCase();
}

function pickFirstText(...values) {
  for (const value of values) {
    const v = clean(value);
    if (v) return v;
  }
  return "";
}

function pickFirstNumber(...values) {
  for (const value of values) {
    if (value === null || value === undefined || value === "") continue;
    const n = Number(value);
    if (Number.isFinite(n) && n > 0) return n;
  }
  return null;
}

function normalizeChilePhone(value) {
  let phone = clean(value).replace(/\D/g, "");

  if (!phone) return "";
  if (/^9\d{8}$/.test(phone)) return `56${phone}`;
  if (/^09\d{8}$/.test(phone)) return `56${phone.slice(1)}`;
  if (/^569\d{8}$/.test(phone)) return phone;
  if (/^56\d{9}$/.test(phone)) return phone;

  return phone;
}

function slug(value) {
  return lower(value)
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]+/g, "_")
    .replace(/^_+|_+$/g, "")
    .replace(/_+/g, "_");
}

function buildDateBucket(value) {
  const date = value ? new Date(value) : new Date();
  const safeDate = Number.isNaN(date.getTime()) ? new Date() : date;

  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/Santiago",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  }).formatToParts(safeDate);

  const map = {};
  for (const part of parts) {
    if (part.type !== "literal") map[part.type] = part.value;
  }

  return `${map.year}${map.month}${map.day}`;
}

function normalizeServiceCode(value) {
  const v = slug(value);
  if (!v) return "organic_whatsapp";
  if (v === "armado") return "postventa_armado";
  if (v === "mantencion" || v === "mantencion_cardio") return "postventa_mantencion";
  return v;
}

function normalizeCaseOriginType(value, serviceCode, sourceTable) {
  const v = slug(value);
  if (v) return v;

  if (serviceCode === "postventa_armado") return "postventa_armado";
  if (serviceCode === "postventa_mantencion") return "postventa_mantencion";
  if (sourceTable === "n8n_postventa_queue") return "postventa_armado";
  if (sourceTable === "n8n_mantenciones_cardio_queue") return "postventa_mantencion";
  return "organic_whatsapp";
}

function resolveCaseTopic(input) {
  const haystack = [
    input.serviceCode,
    input.caseType,
    input.caseOriginType,
    input.messageText
  ]
    .map(slug)
    .filter(Boolean)
    .join(" ");

  if (haystack.includes("reclamo")) return "reclamo";
  if (haystack.includes("garantia") || haystack.includes("warranty")) return "garantia";
  if (haystack.includes("devolucion") || haystack.includes("cambio")) return "devolucion";
  if (haystack.includes("mantencion")) return "mantencion";
  if (haystack.includes("armado") || haystack.includes("instalacion")) return "armado";
  if (haystack.includes("cotizacion") || haystack.includes("quote") || haystack.includes("precio")) return "cotizacion";
  if (haystack.includes("pedido") || haystack.includes("order")) return "pedido";
  if (haystack.includes("despacho") || haystack.includes("envio")) return "despacho";
  if (haystack.includes("pago") || haystack.includes("transferencia")) return "pago";
  if (haystack.includes("human")) return "contacto_humano";
  return "consulta_general";
}

const inputEvent = normalized.input_event || {};
const raw = normalized.raw || {};

const templateReplyContext = (() => {
  try {
    return $("MySQL - Get Template Reply Context").item.json || {};
  } catch (e) {
    return {};
  }
})();

const currentInbound = (() => {
  try {
    return $("MySQL - Get Current Inbound Message").item.json || {};
  } catch (e) {
    return {};
  }
})();

const waId = normalizeChilePhone(
  pickFirstText(
    inputEvent.wa_id,
    inputEvent.phone_normalized
  )
);

const phoneNumberId = pickFirstText(
  inputEvent.phone_number_id,
  raw.phone_number_id,
  currentInbound.phone_number_id,
  templateReplyContext.phone_number_id
);

const explicitCaseId = pickFirstNumber(
  inputEvent.case_id,
  inputEvent.conversation_case_id,
  currentInbound.conversation_case_id
);

const replyContextCaseId = pickFirstNumber(
  templateReplyContext.conversation_case_id
);

const idCustomer = pickFirstNumber(
  inputEvent.id_customer,
  currentInbound.id_customer,
  templateReplyContext.id_customer
);

const idOrder = pickFirstNumber(
  inputEvent.id_order,
  currentInbound.id_order,
  templateReplyContext.id_order
);

const sourceTable = pickFirstText(
  inputEvent.source_table,
  currentInbound.source_table,
  templateReplyContext.source_table
);

const sourceId = pickFirstNumber(
  inputEvent.source_id,
  currentInbound.source_id,
  templateReplyContext.source_id
);

const serviceCode = normalizeServiceCode(
  pickFirstText(
    inputEvent.service_code,
    currentInbound.service_code,
    templateReplyContext.service_code
  )
);

const caseOriginType = normalizeCaseOriginType(
  pickFirstText(
    inputEvent.case_origin_type,
    templateReplyContext.case_origin_type
  ),
  serviceCode,
  sourceTable
);

const caseType = pickFirstText(
  inputEvent.case_type,
  currentInbound.intent,
  templateReplyContext.intent,
  serviceCode
);

const caseTopic = resolveCaseTopic({
  serviceCode,
  caseType,
  caseOriginType,
  messageText: inputEvent.message_text
});

let customerKey = null;
if (idCustomer) {
  customerKey = `prestashop:${idCustomer}`;
} else if (waId) {
  customerKey = `wa:${waId}`;
} else if (clean(raw.email)) {
  customerKey = `email:${lower(raw.email)}`;
} else if (inputEvent.phone_normalized) {
  customerKey = `phone:${normalizeChilePhone(inputEvent.phone_normalized)}`;
}

const threadBucket = buildDateBucket(
  pickFirstText(
    inputEvent.received_at,
    inputEvent.timestamp,
    currentInbound.received_at,
    templateReplyContext.created_at
  )
);

let caseThreadKey = `thread:${threadBucket}`;
if (sourceTable && sourceId) {
  caseThreadKey = `source:${slug(sourceTable)}:${sourceId}:${threadBucket}`;
} else if (idOrder) {
  caseThreadKey = `order:${idOrder}:${threadBucket}`;
}

let caseScopeKey = "";
if (sourceTable && sourceId) {
  caseScopeKey = [
    customerKey,
    serviceCode,
    "queue",
    slug(sourceTable),
    String(sourceId),
    idOrder ? String(idOrder) : "no_order"
  ].join("|");
} else if (idOrder) {
  caseScopeKey = [
    customerKey,
    serviceCode,
    "order",
    String(idOrder),
    caseTopic
  ].join("|");
} else {
  caseScopeKey = [
    customerKey,
    serviceCode,
    caseTopic,
    `thread:${threadBucket}`
  ].join("|");
}

return [
  {
    json: {
      ...normalized,
      resolver_identity: {
        customer_key: customerKey,
        case_scope_key: caseScopeKey,
        case_thread_key: caseThreadKey,
        case_topic: caseTopic,
        active_scope_key: caseScopeKey,
        active_case_key_legacy_candidate: caseScopeKey,
        phone_number_id: phoneNumberId || null,
        thread_bucket: threadBucket
      },
      case_lookup: {
        explicit_case_id: explicitCaseId,
        reply_context_case_id: replyContextCaseId,
        customer_key: customerKey,
        case_scope_key: caseScopeKey,
        case_thread_key: caseThreadKey,
        case_topic: caseTopic,
        service_code: serviceCode,
        case_origin_type: caseOriginType,
        source_table: sourceTable || null,
        source_id: sourceId || null,
        id_order: idOrder || null,
        id_customer: idCustomer || null,
        invoice_number: pickFirstNumber(inputEvent.invoice_number, currentInbound.invoice_number, templateReplyContext.invoice_number),
        wa_id: waId || null,
        phone_number_id: phoneNumberId || null,
        window_hours: 72
      }
    }
  }
];
```

### 9.3 `Code - Build Context Output` propuesto

```javascript
const normalized = $("Code - Normalize Resolver Input").item.json || {};
const identity = (() => {
  try {
    return $("Code - Build Resolver Identity").item.json || {};
  } catch (e) {
    return normalized;
  }
})();

function isEmptyObject(obj) {
  return obj && typeof obj === "object" && !Array.isArray(obj) && Object.keys(obj).length === 0;
}

function first(nodeName) {
  try {
    const items = $(nodeName).all();
    if (!items || items.length === 0) return null;
    const valid = items.map(i => i.json).filter(j => j && !isEmptyObject(j));
    return valid.length ? valid[0] : null;
  } catch (e) {
    return null;
  }
}

function all(nodeName) {
  try {
    const items = $(nodeName).all();
    if (!items || items.length === 0) return [];
    return items.map(i => i.json).filter(j => j && !isEmptyObject(j));
  } catch (e) {
    return [];
  }
}

function lower(value) {
  return String(value || "").toLowerCase().trim();
}

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function bool(value) {
  return value === true || value === 1 || value === "1" || value === "true";
}

function pickFirst(...values) {
  for (const value of values) {
    if (value === null || value === undefined) continue;
    if (typeof value === "number" && Number.isFinite(value)) return value;
    const v = String(value).trim();
    if (v) return value;
  }
  return null;
}

function parseDate(value) {
  if (!value) return null;
  const d = new Date(value);
  return Number.isNaN(d.getTime()) ? null : d;
}

function hoursSince(value) {
  const d = parseDate(value);
  if (!d) return null;
  return Math.floor((Date.now() - d.getTime()) / 3600000);
}

const currentInbound = first("MySQL - Get Current Inbound Message");
const suppression = first("MySQL - Get Suppression");
const activeCase = first("MySQL - Get Active Case");
const recentMessagesRaw = all("MySQL - Get Recent Messages");
const recentCases = all("MySQL - Get Recent Cases");
const templateReplyContext = first("MySQL - Get Template Reply Context");
const recentOutboundOperationalTemplates = all("MySQL - Get Recent Outbound Operational Template");
const armadosContext = all("MySQL - Get Armados Context");
const mantencionesContext = all("MySQL - Get Mantenciones Context");
const recentAgentRuns = all("MySQL - Get Recent Agent Runs");

const inputEvent = identity.input_event || normalized.input_event || {};
const caseLookup = identity.case_lookup || {};
const resolverIdentity = identity.resolver_identity || {};

const identityMatchPriority = Number(activeCase?.identity_match_priority || 99);

let caseResolutionStrategy = "no_case_match";
if (identityMatchPriority === 1) caseResolutionStrategy = "explicit_case_id";
if (identityMatchPriority === 2) caseResolutionStrategy = "reply_context_case";
if (identityMatchPriority === 3) caseResolutionStrategy = "source_ref_active_case";
if (identityMatchPriority === 4) caseResolutionStrategy = "order_service_active_case";
if (identityMatchPriority === 5) caseResolutionStrategy = "scope_key_active_case";
if (identityMatchPriority === 6) caseResolutionStrategy = "customer_topic_window_active_case";

const recentMessages = recentMessagesRaw
  .slice()
  .reverse()
  .map(m => ({
    id: m.id ?? null,
    conversation_case_id: m.conversation_case_id ?? null,
    customer_key: m.customer_key ?? null,
    case_scope_key: m.case_scope_key ?? null,
    case_thread_key: m.case_thread_key ?? null,
    case_topic: m.case_topic ?? null,
    direction: m.direction ?? null,
    message_type: m.message_type ?? null,
    message_text: m.message_text ?? null,
    intent: m.intent ?? null,
    department: m.department ?? null,
    service_code: m.service_code ?? null,
    final_action: m.final_action ?? null,
    message_status: m.message_status ?? null,
    provider_message_id: m.provider_message_id ?? null,
    context_message_id: m.context_message_id ?? null,
    related_provider_message_id: m.related_provider_message_id ?? null,
    source_table: m.source_table ?? null,
    source_id: m.source_id ?? null,
    id_order: m.id_order ?? null,
    id_customer: m.id_customer ?? null,
    invoice_number: m.invoice_number ?? null,
    created_at: m.created_at ?? null,
    received_at: m.received_at ?? null,
    sent_at: m.sent_at ?? null,
    messages_context_priority: m.messages_context_priority ?? null
  }));

const messagesPrioritySet = [...new Set(recentMessagesRaw.map(m => Number(m.messages_context_priority)).filter(n => Number.isFinite(n)))];
let messagesContextStrategy = "none";
if (messagesPrioritySet.includes(1)) messagesContextStrategy = "conversation_case_id";
else if (messagesPrioritySet.includes(2)) messagesContextStrategy = "case_thread_key";
else if (messagesPrioritySet.includes(3)) messagesContextStrategy = "case_scope_key";
else if (messagesPrioritySet.includes(4)) messagesContextStrategy = "wa_id_diagnostic_fallback";

const lastInboundMessageAt = pickFirst(
  currentInbound?.received_at,
  inputEvent.received_at
);

const manualReply = recentMessages.some(m => m.direction === "outbound" && m.final_action === "manual_reply");
const blocked = !!(suppression && bool(suppression.active));
const suppressionReason = suppression?.reason || null;

const lastInboundInHistory = recentMessages
  .filter(m => m.direction === "inbound")
  .slice(-1)[0];

const lastCustomerMessageAt = pickFirst(
  lastInboundInHistory?.received_at,
  lastInboundInHistory?.created_at,
  currentInbound?.received_at,
  inputEvent.received_at
);

const windowHours = hoursSince(lastCustomerMessageAt);
const whatsappWindowOpen = windowHours === null ? null : windowHours < 24;

const context = {
  input_event: {
    ...(inputEvent || {}),
    phone_number_id: pickFirst(
      inputEvent.phone_number_id,
      resolverIdentity.phone_number_id,
      currentInbound?.phone_number_id,
      normalized.raw?.phone_number_id
    ),
    conversation_message_id: currentInbound?.id || null
  },

  customer_context: {
    customer_id: currentInbound?.customer_id || null,
    customer_master_id: recentMessagesRaw.find(m => m.customer_master_id)?.customer_master_id || null,
    id_customer: pickFirst(
      activeCase?.id_customer,
      caseLookup.id_customer,
      recentMessagesRaw.find(m => m.id_customer)?.id_customer
    ),
    customer_key: resolverIdentity.customer_key || caseLookup.customer_key || activeCase?.customer_key || null
  },

  case_context: {
    conversation_case_id: activeCase?.id || caseLookup.explicit_case_id || caseLookup.reply_context_case_id || null,
    case_id: activeCase?.id || caseLookup.explicit_case_id || caseLookup.reply_context_case_id || null,
    customer_key: activeCase?.customer_key || resolverIdentity.customer_key || null,
    case_scope_key: activeCase?.case_scope_key || resolverIdentity.case_scope_key || null,
    case_thread_key: activeCase?.case_thread_key || resolverIdentity.case_thread_key || null,
    case_topic: activeCase?.case_topic || resolverIdentity.case_topic || null,
    lifecycle_status: activeCase?.lifecycle_status || null,
    active_scope_key: activeCase?.active_scope_key || resolverIdentity.active_scope_key || null,
    active_case_key: activeCase?.active_case_key || resolverIdentity.active_case_key_legacy_candidate || null,
    identity_match_priority: identityMatchPriority,
    case_resolution_strategy: caseResolutionStrategy,
    status: activeCase?.status || "none",
    department: activeCase?.department || "unknown",
    service_code: activeCase?.service_code || caseLookup.service_code || "unknown",
    case_type: activeCase?.last_intent || activeCase?.first_intent || resolverIdentity.case_topic || "unknown",
    priority: activeCase?.priority || "normal",
    requires_human: bool(activeCase?.requires_human) || activeCase?.status === "human_required" || activeCase?.status === "waiting_human",
    assigned_to: activeCase?.assigned_to || null,
    message_count: activeCase?.message_count || 0,
    case_view_token: activeCase?.case_view_token || null,
    source_table: activeCase?.source_table || caseLookup.source_table || null,
    source_id: activeCase?.source_id || caseLookup.source_id || null,
    id_order: activeCase?.id_order || caseLookup.id_order || null,
    id_customer: activeCase?.id_customer || caseLookup.id_customer || null,
    invoice_number: activeCase?.invoice_number || caseLookup.invoice_number || null,
    opened_at: activeCase?.opened_at || null,
    reopened_at: activeCase?.reopened_at || null
  },

  service_context: {
    has_service_context: !!(templateReplyContext || recentOutboundOperationalTemplates.length || armadosContext.length || mantencionesContext.length),
    dominant_service: caseLookup.service_code || activeCase?.service_code || "none",
    source_table: caseLookup.source_table || activeCase?.source_table || null,
    source_id: caseLookup.source_id || activeCase?.source_id || null,
    id_order: caseLookup.id_order || activeCase?.id_order || null,
    id_customer: caseLookup.id_customer || activeCase?.id_customer || null,
    invoice_number: caseLookup.invoice_number || activeCase?.invoice_number || null,
    template_context: {
      direct_reply: templateReplyContext || null,
      recent_operational_templates: recentOutboundOperationalTemplates
    },
    assembly_context: armadosContext,
    maintenance_context: mantencionesContext
  },

  conversation_context: {
    last_messages: recentMessages,
    messages_context_strategy: messagesContextStrategy,
    manual_reply,
    whatsapp_window_open: whatsappWindowOpen,
    last_customer_message_at: lastCustomerMessageAt || null,
    hours_since_last_customer_message: windowHours
  },

  business_context: {
    recent_cases: recentCases.slice(0, 10),
    recent_agent_runs: recentAgentRuns.slice(0, 10),
    risk_flags: [],
    blocked,
    suppression_reason: suppressionReason
  },

  resolver_meta: {
    resolver_name: "WA_01_Context_Resolver",
    version: "0.4.0",
    resolved_at: new Date().toISOString(),
    identity_match_priority: identityMatchPriority,
    case_resolution_strategy: caseResolutionStrategy,
    messages_context_strategy: messagesContextStrategy
  }
};

return [{ json: context }];
```

## 10. Compatibilidad downstream

### AI Orchestrator - Router Master2

Hoy espera:

- `input_event`
- `customer_context`
- `case_context`
- `service_context`
- `conversation_context`
- `business_context`

Conviene entregarle nuevo:

- `conversation_case_id`
- `case_scope_key`
- `case_thread_key`
- `customer_key`
- `lifecycle_status`
- `identity_match_priority`
- `case_resolution_strategy`

Impacto:

- no requiere cambio obligatorio si se mantienen los campos legacy
- mejora la capacidad del router para no mezclar casos

### AI_AGENT_Postventa / Sales / SAC

Hoy consumen:

- `input_event`
- `service_context`
- `customer_context`
- `case_context`
- `business_context`

Conviene nuevo:

- `conversation_case_id`
- `case_scope_key`
- `customer_key`
- `manual_reply`
- `blocked`
- `phone_number_id`
- `whatsapp_window_open`

Impacto:

- no rompe compatibilidad
- habilita a futuro decisiones más fuertes sin rediseñar input después

### OPS_Response_Executor

Conviene recibir desde el resolver:

- `conversation_case_id`
- `case_scope_key`
- `case_thread_key`
- `customer_key`
- `manual_reply`
- `blocked`
- `phone_number_id`
- `whatsapp_window_open`

Impacto:

- deja preparado el sender para identidad fuerte futura

### OPS_Handoff_Manager

Ya está en transición de identidad fuerte.

Conviene que el resolver entregue:

- `customer_key`
- `case_scope_key`
- `case_thread_key`
- `case_topic`
- `conversation_case_id`
- `source_table`
- `source_id`
- `id_order`
- `id_customer`
- `invoice_number`

Impacto:

- reduce colisiones
- alinea Fase B parcial de Handoff con el contexto de entrada

### OPS_Response_Executor_SendWhatsApp

No se modifica ahora, pero debe recibir:

- `conversation_case_id`
- `case_scope_key`
- `customer_key`
- `phone_number_id`

### OPS_Case_Closer

No se modifica ahora, pero debe recibir:

- `conversation_case_id`
- `case_scope_key`
- `active_case_key` legacy
- `source_table`
- `source_id`
- `id_order`

Conclusión:

- el resolver puede entregar identidad fuerte nueva sin romper a nadie si mantiene los campos actuales

## 11. Riesgos de implementación

- si `n8n_conversation_messages` todavía no tiene `customer_key`, `case_scope_key`, `case_thread_key`, `case_topic`, la query nueva de mensajes requiere adaptación parcial
- si el inbound raw no trae `service_code` y el outbound relacionado tampoco, `case_topic` puede caer a `consulta_general`
- si el ecosistema aún tiene casos viejos sin `lifecycle_status`, la query debe seguir haciendo fallback a `status`
- la recuperación de mensajes por `case_thread_key` será útil solo cuando sender/HUB también empiecen a persistirlo
- durante la transición coexistirán casos viejos sin identidad nueva y casos nuevos con identidad fuerte

## 12. Plan incremental de implementación

1. Modificar `Code - Normalize Resolver Input`
2. Ajustar `MySQL - Get Template Reply Context` para exponer `conversation_case_id` y, si existen, campos nuevos
3. Insertar `Code - Build Resolver Identity`
4. Reemplazar `MySQL - Get Active Case`
5. Reemplazar `MySQL - Get Recent Messages`
6. Modificar `Code - Build Context Output`
7. Dejar `Get Recent Cases` como analítica secundaria
8. Validar downstream sin tocar Router/agentes

Orden recomendado de despliegue:

- primero queries y nodos code sin borrar campos legacy
- luego smoke tests con fixtures
- recién después revisar si `Get Recent Cases` y customer detail necesitan ajustes finos

## 13. Test plan mínimo

1. Caso con `conversation_case_id` explícito
   - debe resolver por prioridad 1

2. Inbound que responde a outbound con `conversation_case_id`
   - debe resolver por prioridad 2

3. Caso con `source_table + source_id`
   - debe resolver por prioridad 3

4. Caso con `id_order + service_code`
   - debe resolver por prioridad 4

5. Caso con `case_scope_key`
   - debe resolver por prioridad 5

6. Cliente con dos casos abiertos de servicios distintos
   - no debe mezclar armado con mantención o SAC

7. Cliente con dos pedidos distintos
   - no debe mezclar casos solo por teléfono

8. Caso orgánico dentro de ventana
   - debe resolver por `customer_key + service_code + case_topic + ventana`

9. Caso orgánico fuera de ventana
   - no debe matchear como caso activo

10. Caso cerrado con mismo teléfono
   - no debe ser tomado como activo

11. Mensajes recientes recuperados por `conversation_case_id`
   - `messages_context_strategy = conversation_case_id`

12. Mensajes recientes recuperados por fallback `wa_id` solo como diagnóstico
   - `messages_context_strategy = wa_id_diagnostic_fallback`

13. Payload sin `phone_number_id`
   - el output no debe romperse
   - `phone_number_id = null` permitido

14. Payload con `manual_reply` reciente
   - `conversation_context.manual_reply = true`

## Criterio de aceptación

- `WA_01_Context_Resolver` deja de resolver caso activo por `wa_id` solo
- el output final entrega identidad fuerte
- Router recibe suficiente contexto para no mezclar casos
- los agentes reciben `conversation_case_id` y `case_scope_key`
- Sender y Closer quedan preparados para usar identidad fuerte después
- se mantiene compatibilidad legacy con `active_case_key`
- no se requieren constraints nuevas
- no se elimina ninguna columna legacy
