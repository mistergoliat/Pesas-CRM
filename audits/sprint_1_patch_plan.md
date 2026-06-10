# Sprint 1 Patch Plan

## Alcance

Este plan solo cubre los workflows autorizados:

1. `ops-response-executor-sendwhatsapp_OjXdQLuEASUySYJZ.json`
2. `ops-response-executor_thYGshaPfWhB7ywN.json`
3. `ops-case-closer_lLBqxa5xEuWmS3OP.json`
4. `ops-handoff-manager_YWNXWEKjtstgckbq.json`

Fuera de alcance en este sprint:

- Router
- agentes
- Context Resolver
- prompts
- renombre de tablas
- refactor global
- cambios de arquitectura
- generacion de JSON final de importacion

Nota operativa:

Para cumplir exactamente los requerimientos de bloqueo, identidad de caso y URL dinamica, hacen falta algunos parches de soporte en nodos adyacentes dentro de los mismos workflows permitidos. Estan incluidos abajo y marcados como `soporte minimo`.

## 1. OPS_Response_Executor_SendWhatsApp

### 1.1 Nodo `Code - Build Meta WhatsApp Payload` (`soporte minimo`)

**Diagnostico breve**

Este nodo hoy hace dos cosas que chocan con el sprint:

- usa fallback silencioso a `1030337916832905`
- no propaga `active_case_key` ni suficiente identidad de caso para el update posterior

**Codigo actual relevante**

```javascript
const phoneNumberId = pickFirst(
  sendRequest.phone_number_id,
  inputEvent.phone_number_id,
  finalCase.phone_number_id,
  data.phone_number_id,
  "1030337916832905"
);
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $json || {};

function cleanText(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function asObject(value) {
  return value && typeof value === "object" && !Array.isArray(value) ? value : {};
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

const sendRequest = asObject(data.send_request);
const inputEvent = asObject(data.input_event);
const customerContext = asObject(data.customer_context);
const caseUpdate = asObject(data.case_update);
const serviceContext = asObject(data.service_context);
const finalCase = asObject(data.final_case);
const caseContext = asObject(data.case_context);
const handoffContext = asObject(data.handoff_context);
const responsePolicy = asObject(data.response_policy);
const decision = asObject(data.decision || responsePolicy.decision);

const explicitSendPrepared = sendRequest.send_prepared === true;

const recipientPhone = normalizeChilePhone(
  sendRequest.recipient_phone ||
  inputEvent.phone_normalized ||
  inputEvent.wa_id ||
  finalCase.wa_id ||
  customerContext.phone ||
  customerContext.phone_normalized ||
  data.raw_agent_output?.input_event?.phone_normalized ||
  data.raw_agent_output?.input_event?.wa_id
);

const text = cleanText(
  sendRequest.text ||
  data.message?.text ||
  data.whatsapp_text
);

const phoneNumberId = pickFirst(
  sendRequest.phone_number_id,
  inputEvent.phone_number_id,
  finalCase.phone_number_id,
  handoffContext.phone_number_id,
  data.phone_number_id,
  data.raw_agent_output?.input_event?.phone_number_id
);

const conversationCaseId = pickFirstNumber(
  sendRequest.conversation_case_id,
  sendRequest.case_id,
  data.conversation_case_id,
  data.case_id,
  finalCase.conversation_case_id,
  finalCase.id,
  caseUpdate.conversation_case_id,
  caseContext.conversation_case_id,
  caseContext.case_id,
  caseContext.id,
  handoffContext.case_id,
  data.raw_agent_output?.conversation_case_id,
  data.raw_agent_output?.case_id
);

const activeCaseKey = pickFirst(
  sendRequest.active_case_key,
  data.active_case_key,
  finalCase.active_case_key,
  caseUpdate.active_case_key,
  caseContext.active_case_key,
  handoffContext.active_case_key,
  data.raw_agent_output?.active_case_key
);

const blocks = [];
const sendWarnings = Array.isArray(data.send_warnings) ? [...data.send_warnings] : [];

if (!explicitSendPrepared) {
  blocks.push({
    code: "send_not_prepared",
    reason: "Input did not explicitly prepare send_request.send_prepared = true."
  });
}

if (!recipientPhone) {
  blocks.push({
    code: "missing_recipient_phone",
    reason: "Recipient phone is empty."
  });
}

if (!phoneNumberId) {
  blocks.push({
    code: "missing_phone_number_id",
    reason: "WhatsApp phone_number_id is empty."
  });
}

if (!text) {
  blocks.push({
    code: "missing_text_body",
    reason: "WhatsApp text.body is empty."
  });
}

if (text.length > 4000) {
  blocks.push({
    code: "text_too_long",
    reason: "WhatsApp text.body exceeds 4000 characters."
  });
}

const sendPrepared = blocks.length === 0;

const payload = sendPrepared
  ? {
      messaging_product: "whatsapp",
      recipient_type: "individual",
      to: recipientPhone,
      type: "text",
      text: {
        preview_url: false,
        body: text
      }
    }
  : null;

const outboundIntent = pickFirst(
  responsePolicy.intent,
  data.intent,
  caseUpdate.case_type,
  finalCase.last_intent,
  decision.action_type,
  "auto_reply"
);

const outboundFinalAction = pickFirst(
  responsePolicy.action,
  data.final_action,
  data.action_type,
  decision.action_type,
  "reply"
);

return [
  {
    json: {
      ...data,

      send_prepared: sendPrepared,
      send_blocks: blocks,
      send_warnings: sendWarnings,

      recipient_phone: recipientPhone || null,
      phone_number_id: phoneNumberId || null,
      whatsapp_text: text || null,
      meta_payload: payload,

      outbound_context: {
        wa_id: recipientPhone || null,

        contact_name: pickFirst(
          inputEvent.contact_name,
          finalCase.contact_name,
          customerContext.full_name,
          customerContext.name
        ),

        phone_number_id: phoneNumberId || null,

        provider_message_id_inbound: pickFirst(
          inputEvent.provider_message_id,
          inputEvent.message_id,
          inputEvent.id
        ),

        related_provider_message_id: pickFirst(
          inputEvent.provider_message_id,
          inputEvent.message_id,
          inputEvent.id
        ),

        department: pickFirst(
          caseUpdate.department,
          finalCase.department,
          data.department,
          "SAC"
        ),

        intent: outboundIntent,
        final_action: outboundFinalAction,

        service_code: pickFirst(
          caseUpdate.service_code,
          finalCase.service_code,
          serviceContext.service_code,
          data.service_code,
          "organic_whatsapp"
        ),

        source_table: caseUpdate.source_table || finalCase.source_table || serviceContext.source_table || null,
        source_id: caseUpdate.source_id ?? finalCase.source_id ?? serviceContext.source_id ?? null,
        id_order: caseUpdate.id_order ?? finalCase.id_order ?? serviceContext.id_order ?? null,
        id_customer: caseUpdate.id_customer ?? finalCase.id_customer ?? serviceContext.id_customer ?? customerContext.id_customer ?? null,
        invoice_number: caseUpdate.invoice_number ?? finalCase.invoice_number ?? serviceContext.invoice_number ?? null,

        conversation_case_id: conversationCaseId,
        case_id: conversationCaseId,
        active_case_key: activeCaseKey || null
      }
    }
  }
];
```

**Inputs esperados**

- `send_request`
- `input_event`
- `case_update`
- `final_case`
- `case_context`
- `handoff_context`

**Outputs generados**

- `phone_number_id` sin fallback silencioso
- `outbound_context.conversation_case_id`
- `outbound_context.active_case_key`
- `send_blocks`
- `send_warnings`

**Riesgos del cambio**

- si hay payloads viejos que dependian del fallback hardcodeado, se van a bloquear en lugar de salir por una linea equivocada
- si `active_case_key` nunca llega desde upstream, el update seguira bajando a las estrategias 3 o 4

### 1.2 Nodo `Code - Prepare Insert Outbound Message Query`

**Diagnostico breve**

El insert outbound no guarda `conversation_case_id` aunque el valor ya existe en memoria. Eso rompe trazabilidad mensaje-caso.

**Codigo actual relevante**

```javascript
INSERT INTO n8n_conversation_messages (
  direction,
  provider_message_id,
  related_provider_message_id,
  wa_id,
  contact_name,
  phone_number_id,
  message_type,
  message_text,
  intent,
  department,
  final_action,
  message_status,
  service_code,
  source_table,
  source_id,
  id_order,
  id_customer,
  invoice_number,
  sent_at,
  created_at
)
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $("Code - Build Meta WhatsApp Payload").item.json || {};
const sendResponse = $json || {};

function sqlString(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  return `'${String(value).replace(/\\/g, "\\\\").replace(/'/g, "''")}'`;
}

function sqlNumber(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  const n = Number(value);
  if (!Number.isFinite(n)) return "NULL";
  return String(n);
}

function pickFirst(...values) {
  for (const value of values) {
    if (value === null || value === undefined) continue;
    const v = String(value).trim();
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

const ctx = data.outbound_context || {};
const warnings = Array.isArray(data.send_warnings) ? [...data.send_warnings] : [];

const providerMessageId = pickFirst(
  sendResponse.messages?.[0]?.id,
  sendResponse.message_id,
  sendResponse.id
);

const waId = pickFirst(
  ctx.wa_id,
  data.recipient_phone,
  data.input_event?.wa_id,
  data.input_event?.phone_normalized
);

const messageText = pickFirst(
  data.whatsapp_text,
  data.message?.text
);

const conversationCaseId = pickFirstNumber(
  ctx.conversation_case_id,
  ctx.case_id,
  data.final_case?.conversation_case_id,
  data.final_case?.id,
  data.case_update?.conversation_case_id,
  data.case_context?.conversation_case_id,
  data.case_context?.case_id,
  data.case_context?.id,
  data.conversation_case_id,
  data.case_id
);

if (!conversationCaseId) {
  warnings.push({
    code: "missing_conversation_case_id_for_outbound_insert",
    reason: "Outbound message will be inserted with NULL conversation_case_id."
  });
}

const query = `
INSERT INTO n8n_conversation_messages (
  direction,
  provider_message_id,
  related_provider_message_id,
  conversation_case_id,
  wa_id,
  contact_name,
  phone_number_id,
  message_type,
  message_text,
  intent,
  department,
  final_action,
  message_status,
  service_code,
  source_table,
  source_id,
  id_order,
  id_customer,
  invoice_number,
  sent_at,
  created_at
)
VALUES (
  'outbound',
  ${sqlString(providerMessageId)},
  ${sqlString(ctx.related_provider_message_id)},
  ${sqlNumber(conversationCaseId)},
  ${sqlString(waId)},
  ${sqlString(ctx.contact_name)},
  ${sqlString(ctx.phone_number_id)},
  'text',
  ${sqlString(messageText)},
  ${sqlString(ctx.intent || "auto_reply")},
  ${sqlString(ctx.department || "SAC")},
  ${sqlString(ctx.final_action || "reply")},
  'sent',
  ${sqlString(ctx.service_code || "organic_whatsapp")},
  ${sqlString(ctx.source_table)},
  ${sqlNumber(ctx.source_id)},
  ${sqlNumber(ctx.id_order)},
  ${sqlNumber(ctx.id_customer)},
  ${sqlNumber(ctx.invoice_number)},
  CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
  CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')
);
`;

return [
  {
    json: {
      ...data,
      send_response: sendResponse,
      provider_message_id: providerMessageId,
      send_warnings: warnings,
      outbound_context: {
        ...ctx,
        conversation_case_id: conversationCaseId
      },
      insert_outbound_message_query: query
    }
  }
];
```

**Inputs esperados**

- `outbound_context`
- `final_case`
- `case_update`
- `case_context`
- respuesta HTTP de Meta

**Outputs generados**

- query con `conversation_case_id`
- `send_warnings` cuando se inserta `NULL`

**Riesgos del cambio**

- si la columna `conversation_case_id` no existe en `n8n_conversation_messages`, el insert va a fallar
- si el flujo depende hoy de tolerar trazabilidad rota, el warning va a mostrar deuda que antes quedaba oculta

### 1.3 Nodo `Code - Prepare Update Case Query`

**Diagnostico breve**

Hoy actualiza el caso solo por `wa_id`, con `ORDER BY updated_at DESC`. Eso es ambiguo cuando hay dos casos abiertos del mismo numero.

**Codigo actual relevante**

```javascript
WHERE wa_id = ${sqlString(waId)}
  AND status NOT IN ('closed', 'archived', 'resolved')
ORDER BY updated_at DESC, id DESC
LIMIT 1;
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $("Code - Prepare Insert Outbound Message Query").item.json || {};

function sqlString(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  return `'${String(value).replace(/\\/g, "\\\\").replace(/'/g, "''")}'`;
}

function sqlNumber(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  const n = Number(value);
  if (!Number.isFinite(n)) return "NULL";
  return String(n);
}

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function pickFirst(...values) {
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

const ctx = data.outbound_context || {};
const inputEvent = data.input_event || {};
const caseUpdate = data.case_update || {};
const serviceContext = data.service_context || {};
const finalCase = data.final_case || {};
const caseContext = data.case_context || {};

const warnings = Array.isArray(data.send_warnings) ? [...data.send_warnings] : [];

const waId = pickFirst(
  ctx.wa_id,
  data.recipient_phone,
  inputEvent.wa_id,
  inputEvent.phone_normalized,
  finalCase.wa_id
);

const conversationCaseId = pickFirstNumber(
  ctx.conversation_case_id,
  ctx.case_id,
  data.conversation_case_id,
  data.case_id,
  finalCase.conversation_case_id,
  finalCase.id,
  caseUpdate.conversation_case_id,
  caseContext.conversation_case_id,
  caseContext.case_id,
  caseContext.id
);

const activeCaseKey = pickFirst(
  ctx.active_case_key,
  data.active_case_key,
  finalCase.active_case_key,
  caseUpdate.active_case_key,
  caseContext.active_case_key
);

const serviceCode = pickFirst(
  ctx.service_code,
  caseUpdate.service_code,
  serviceContext.service_code,
  finalCase.service_code,
  "organic_whatsapp"
);

const caseType = pickFirst(
  ctx.intent,
  caseUpdate.case_type,
  data.intent,
  finalCase.last_intent,
  "auto_reply"
);

const finalAction = pickFirst(
  ctx.final_action,
  data.final_action,
  data.action_type,
  data.decision?.action_type,
  "reply"
);

const providerMessageId = pickFirst(data.provider_message_id);

const sourceTable = ctx.source_table || caseUpdate.source_table || serviceContext.source_table || finalCase.source_table || null;
const sourceId = pickFirstNumber(ctx.source_id, caseUpdate.source_id, serviceContext.source_id, finalCase.source_id);
const idOrder = pickFirstNumber(ctx.id_order, caseUpdate.id_order, serviceContext.id_order, finalCase.id_order);
const idCustomer = pickFirstNumber(ctx.id_customer, caseUpdate.id_customer, serviceContext.id_customer, finalCase.id_customer);
const invoiceNumber = pickFirstNumber(ctx.invoice_number, caseUpdate.invoice_number, serviceContext.invoice_number, finalCase.invoice_number);

const shouldPreserveHumanRequired =
  finalCase.status === "human_required" ||
  finalCase.status === "waiting_human" ||
  caseUpdate.status === "human_required" ||
  data.response_policy?.context_mode === "human_required_case";

let whereClause = null;
let identityStrategy = null;

if (conversationCaseId) {
  whereClause = `id = ${sqlNumber(conversationCaseId)}`;
  identityStrategy = "conversation_case_id";
} else if (activeCaseKey) {
  whereClause = `active_case_key = ${sqlString(activeCaseKey)}`;
  identityStrategy = "active_case_key";
} else if (waId && sourceTable && sourceId !== null) {
  whereClause = `wa_id = ${sqlString(waId)} AND source_table = ${sqlString(sourceTable)} AND source_id = ${sqlNumber(sourceId)}`;
  identityStrategy = "wa_id_source_table_source_id";
} else if (waId && idOrder !== null) {
  whereClause = `wa_id = ${sqlString(waId)} AND id_order = ${sqlNumber(idOrder)}`;
  identityStrategy = "wa_id_id_order";
}

let skipped = false;

if (!whereClause) {
  skipped = true;
  warnings.push({
    code: "insufficient_case_identity_for_update",
    reason: "No conversation_case_id/case_id, active_case_key, wa_id+source_table+source_id or wa_id+id_order were available. Case update skipped."
  });
}

const query = skipped
  ? `
UPDATE n8n_conversation_cases
SET updated_at = updated_at
WHERE 0 = 1;
`
  : `
UPDATE n8n_conversation_cases
SET
  last_message_id = ${sqlString(providerMessageId)},
  last_intent = ${sqlString(caseType)},
  final_action = ${sqlString(finalAction)},
  bot_replied = 1,
  bot_replied_at = CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
  requires_human = CASE
    WHEN ${shouldPreserveHumanRequired ? "1" : "0"} = 1 THEN 1
    ELSE requires_human
  END,
  status = CASE
    WHEN ${shouldPreserveHumanRequired ? "1" : "0"} = 1 THEN status
    WHEN status IN ('new', 'pending', 'waiting_customer') THEN 'open'
    WHEN status IS NULL OR status = '' THEN 'open'
    ELSE status
  END,
  service_code = CASE
    WHEN service_code IS NULL OR service_code = '' OR service_code = 'organic_whatsapp'
      THEN ${sqlString(serviceCode)}
    ELSE service_code
  END,
  source_table = COALESCE(source_table, ${sqlString(sourceTable)}),
  source_id = COALESCE(source_id, ${sqlNumber(sourceId)}),
  id_order = COALESCE(id_order, ${sqlNumber(idOrder)}),
  id_customer = COALESCE(id_customer, ${sqlNumber(idCustomer)}),
  invoice_number = COALESCE(invoice_number, ${sqlNumber(invoiceNumber)}),
  message_count = COALESCE(message_count, 0) + 1,
  last_message_at = CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
  updated_at = CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')
WHERE ${whereClause}
  AND status NOT IN ('closed', 'archived', 'resolved')
${identityStrategy === "wa_id_source_table_source_id" || identityStrategy === "wa_id_id_order"
  ? "ORDER BY updated_at DESC, id DESC"
  : ""}
LIMIT 1;
`;

return [
  {
    json: {
      ...data,
      send_warnings: warnings,
      case_update_execution: {
        skipped,
        identity_strategy: identityStrategy,
        conversation_case_id: conversationCaseId,
        active_case_key: activeCaseKey || null
      },
      update_case_query: query
    }
  }
];
```

**Inputs esperados**

- `outbound_context`
- `input_event`
- `case_update`
- `service_context`
- `final_case`
- `case_context`

**Outputs generados**

- `update_case_query`
- `case_update_execution.identity_strategy`
- `case_update_execution.skipped`
- warning `insufficient_case_identity_for_update`

**Riesgos del cambio**

- si algunos casos dependian de actualizar "el ultimo caso del wa_id" aunque fuera ambiguo, ahora van a quedar sin update
- la estrategia 3 o 4 sigue pudiendo tocar mas de un caso potencial si hay datos inconsistentes, pero ya no cae al caso mas ambiguo de `wa_id` solo

### 1.4 Nodo `HTTP Request`

**Diagnostico breve**

La URL esta fija a un `phone_number_id` unico. Eso invalida la supuesta resolucion dinamica del remitente.

**Configuracion actual relevante**

```text
URL: https://graph.facebook.com/v25.0/1030337916832905/messages
```

**Configuracion corregida para pegar en n8n**

Campo `URL`:

```text
=https://graph.facebook.com/v25.0/{{$json.phone_number_id}}/messages
```

**Inputs esperados**

- `$json.phone_number_id` desde `Code - Build Meta WhatsApp Payload`

**Outputs generados**

- request al numero emisor correcto

**Riesgos del cambio**

- cualquier flujo que llegue sin `phone_number_id` ahora se bloqueara antes del HTTP, que es el comportamiento deseado

### 1.5 Nodo `Code - Return Send Result` (`soporte minimo`)

**Diagnostico breve**

Hoy siempre reporta `case_update.updated = true`, aunque el update se haya omitido por identidad insuficiente. Tampoco expone warnings del insert o del update.

**Codigo actual relevante**

```javascript
case_update: {
  updated: true,
  service_code: data.outbound_context?.service_code || null,
  department: data.outbound_context?.department || null,
  final_action: data.outbound_context?.final_action || "reply"
}
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $("Code - Prepare Update Case Query").item.json || {};

const warnings = Array.isArray(data.send_warnings) ? data.send_warnings : [];
const skippedCaseUpdate = data.case_update_execution?.skipped === true;

return [
  {
    json: {
      sender: {
        name: "OPS_Response_Executor_SendWhatsApp",
        version: "0.3.0",
        mode: "real"
      },

      result: {
        success: true,
        sent: true,
        provider_message_id: data.provider_message_id || null,
        recipient_phone: data.recipient_phone || null,
        message_status: "sent",
        warnings
      },

      outbound_message: {
        channel: "whatsapp",
        to: data.recipient_phone || null,
        text: data.whatsapp_text || null
      },

      case_update: {
        updated: !skippedCaseUpdate,
        skipped: skippedCaseUpdate,
        identity_strategy: data.case_update_execution?.identity_strategy || null,
        conversation_case_id: data.outbound_context?.conversation_case_id || null,
        active_case_key: data.outbound_context?.active_case_key || null,
        service_code: data.outbound_context?.service_code || null,
        department: data.outbound_context?.department || null,
        final_action: data.outbound_context?.final_action || "reply",
        warning_codes: warnings.map(w => w.code || "warning")
      },

      send_warnings: warnings,
      send_response: data.send_response || null
    }
  }
];
```

**Inputs esperados**

- salida de `Code - Prepare Update Case Query`

**Outputs generados**

- warnings visibles
- `case_update.updated` real
- `identity_strategy`

**Riesgos del cambio**

- consumers downstream que asumian `case_update.updated = true` siempre tendran que tolerar `false`

## 2. OPS_Response_Executor

### 2.1 Nodo `Code - Normalize Executor Input` (`soporte minimo`)

**Diagnostico breve**

Este nodo hoy:

- hardcodea `phone_number_id`
- no expone `manual_reply`
- no expone `suppress_auto_reply`
- no expone `whatsapp_window_open`
- no preserva `conversation_case_id` ni `active_case_key` de forma util

Sin este parche, el nodo de validacion no puede bloquear de forma confiable.

**Codigo actual relevante**

```javascript
const phoneNumberId = pickFirst(
  inputEvent.phone_number_id,
  input.phone_number_id,
  "1030337916832905"
);
```

**Codigo completo corregido para pegar en n8n**

```javascript
const input = $json || {};

function cleanText(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function asObject(value) {
  return value && typeof value === "object" && !Array.isArray(value) ? value : {};
}

function asArray(value) {
  return Array.isArray(value) ? value : [];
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

function normalizeAction(value) {
  const v = cleanText(value);

  if (v === "human_review") return "handoff_to_human";
  if (v === "request_quote_tool") return "tool_request";

  return v || "handoff_to_human";
}

function boolOrNull(value) {
  if (value === true || value === 1 || value === "1" || value === "true") return true;
  if (value === false || value === 0 || value === "0" || value === "false") return false;
  return null;
}

function pickFirstBool(...values) {
  for (const value of values) {
    const normalized = boolOrNull(value);
    if (normalized !== null) return normalized;
  }
  return null;
}

const rawInput = input.raw_agent_output || input;

const agent = asObject(input.agent || rawInput.agent);
const decision = asObject(input.decision || rawInput.decision);
const message = asObject(input.message || rawInput.message);
const caseUpdate = asObject(input.case_update || rawInput.case_update);
const toolRequest = asObject(input.tool_request || rawInput.tool_request);
const nextSteps = asObject(input.next_steps || rawInput.next_steps);
const safety = asObject(input.safety || rawInput.safety);

const inputEvent = asObject(input.input_event || rawInput.input_event);
const customerContext = asObject(input.customer_context || rawInput.customer_context);
const businessContext = asObject(input.business_context || rawInput.business_context);
const caseContext = asObject(input.case_context || rawInput.case_context);
const serviceContext = asObject(input.service_context || rawInput.service_context);
const finalCase = asObject(input.final_case || rawInput.final_case);
const handoffContext = asObject(input.handoff_context || rawInput.handoff_context);
const responsePolicy = asObject(input.response_policy || rawInput.response_policy);
const responsePolicyGuardrails = asObject(input.response_policy_guardrails || rawInput.response_policy_guardrails);

const waId = pickFirst(
  inputEvent.wa_id,
  inputEvent.phone_normalized,
  input.wa_id,
  input.phone_normalized,
  customerContext.phone,
  customerContext.phone_normalized,
  caseContext.wa_id,
  finalCase.wa_id
);

const phoneNormalized = pickFirst(
  inputEvent.phone_normalized,
  inputEvent.wa_id,
  input.phone_normalized,
  input.wa_id,
  customerContext.phone_normalized,
  customerContext.phone,
  waId
);

const phoneNumberId = pickFirst(
  inputEvent.phone_number_id,
  input.phone_number_id,
  finalCase.phone_number_id,
  handoffContext.phone_number_id
);

const messageText = cleanText(message.text || input.response_text || input.reply_text);

const actionType = normalizeAction(
  input.final_action ||
  input.action_type ||
  decision.action_type ||
  caseUpdate.case_action
);

const conversationCaseId = pickFirstNumber(
  input.conversation_case_id,
  rawInput.conversation_case_id,
  input.case_id,
  rawInput.case_id,
  caseContext.conversation_case_id,
  caseContext.case_id,
  caseContext.id,
  finalCase.conversation_case_id,
  finalCase.id,
  handoffContext.case_id
);

const activeCaseKey = pickFirst(
  input.active_case_key,
  rawInput.active_case_key,
  caseContext.active_case_key,
  finalCase.active_case_key,
  handoffContext.active_case_key
);

const manualReply = pickFirstBool(
  input.manual_reply,
  rawInput.manual_reply,
  responsePolicyGuardrails.last_outbound_was_manual,
  responsePolicyGuardrails.last_outbound?.final_action === "manual_reply" ? true : null
);

const suppressAutoReply = pickFirstBool(
  input.suppress_auto_reply,
  rawInput.suppress_auto_reply,
  caseUpdate.suppress_auto_reply,
  finalCase.suppress_auto_reply,
  handoffContext.suppress_auto_reply
);

const whatsappWindowOpen = pickFirstBool(
  input.whatsapp_window_open,
  rawInput.whatsapp_window_open,
  finalCase.whatsapp_window_open,
  caseContext.whatsapp_window_open,
  handoffContext.whatsapp_window_open
);

const normalized = {
  executor: {
    name: "OPS_Response_Executor",
    version: "0.3.0",
    mode: "real"
  },

  agent: {
    name: cleanText(agent.name || "UNKNOWN_AGENT"),
    version: cleanText(agent.version || "0.1.0")
  },

  decision: {
    action_type: actionType,
    requires_human:
      decision.requires_human === true ||
      input.requires_human === true ||
      caseUpdate.status === "human_required",
    confidence: Number(decision.confidence ?? input.confidence ?? 0),
    risk_level: cleanText(decision.risk_level || input.risk_level || "medium"),
    allowed_to_auto_reply:
      decision.allowed_to_auto_reply === true ||
      safety.allowed_to_auto_reply === true ||
      input.allowed_to_auto_reply === true
  },

  message: {
    channel: cleanText(message.channel || "whatsapp"),
    text: messageText,
    template_required: message.template_required === true
  },

  case_update: {
    case_action: cleanText(caseUpdate.case_action || "update_or_create"),
    department: cleanText(caseUpdate.department || input.department || "SAC"),
    service_code: cleanText(caseUpdate.service_code || input.service_code || "organic_whatsapp"),
    case_origin_type: cleanText(caseUpdate.case_origin_type || input.case_origin_type || "organic_whatsapp"),
    case_type: cleanText(caseUpdate.case_type || input.case_type || input.intent || "consulta_general"),
    priority: cleanText(caseUpdate.priority || input.priority || "normal"),
    status: cleanText(caseUpdate.status || "open"),
    suppress_auto_reply: suppressAutoReply === true,

    source_table: caseUpdate.source_table || serviceContext.source_table || finalCase.source_table || null,
    source_id: caseUpdate.source_id ?? serviceContext.source_id ?? finalCase.source_id ?? null,
    id_order: caseUpdate.id_order ?? serviceContext.id_order ?? finalCase.id_order ?? null,
    id_customer: caseUpdate.id_customer ?? serviceContext.id_customer ?? finalCase.id_customer ?? customerContext.id_customer ?? null,
    invoice_number: caseUpdate.invoice_number ?? serviceContext.invoice_number ?? finalCase.invoice_number ?? null,
    conversation_case_id: conversationCaseId
  },

  tool_request: {
    required: toolRequest.required === true,
    tool_name: toolRequest.tool_name || null,
    input: asObject(toolRequest.input)
  },

  safety: {
    blocked: safety.blocked === true,
    allowed_to_auto_reply:
      safety.allowed_to_auto_reply === true ||
      decision.allowed_to_auto_reply === true ||
      input.allowed_to_auto_reply === true,
    blocked_reason: safety.blocked_reason || null
  },

  next_steps: {
    ...nextSteps,
    target_workflow: cleanText(nextSteps.target_workflow || input.next_workflow || input.route_to)
  },

  input_event: {
    ...inputEvent,
    wa_id: waId,
    phone_normalized: phoneNormalized,
    phone_number_id: phoneNumberId || null,
    contact_name: pickFirst(
      inputEvent.contact_name,
      customerContext.full_name,
      customerContext.name
    ),
    provider_message_id: pickFirst(
      inputEvent.provider_message_id,
      inputEvent.message_id,
      inputEvent.id
    ),
    context_message_id: cleanText(inputEvent.context_message_id),
    message_type: cleanText(inputEvent.message_type || "text"),
    message_text: cleanText(inputEvent.message_text || inputEvent.text),
    received_at: cleanText(inputEvent.received_at),
    timestamp: cleanText(inputEvent.timestamp)
  },

  conversation_case_id: conversationCaseId,
  active_case_key: activeCaseKey || null,
  manual_reply: manualReply === true,
  suppress_auto_reply: suppressAutoReply === true,
  whatsapp_window_open: whatsappWindowOpen,

  customer_context: customerContext,
  business_context: businessContext,
  case_context: caseContext,
  service_context: serviceContext,
  final_case: finalCase,
  handoff_context: handoffContext,
  response_policy: responsePolicy,
  response_policy_guardrails: responsePolicyGuardrails,
  conversation_context: asObject(input.conversation_context || rawInput.conversation_context),
  events: asArray(input.events || rawInput.events),
  raw_agent_output: rawInput
};

return [{ json: normalized }];
```

**Inputs esperados**

- output de agente o policy
- `case_context`
- `final_case` o `handoff_context` cuando existan

**Outputs generados**

- `manual_reply`
- `suppress_auto_reply`
- `whatsapp_window_open`
- `conversation_case_id`
- `active_case_key`
- `phone_number_id` sin fallback silencioso

**Riesgos del cambio**

- payloads que antes se "completaban solos" con `phone_number_id` hardcodeado van a pasar a estado bloqueado
- si algun flujo no provee `whatsapp_window_open`, el valor quedara `null` y no bloqueara por ventana hasta que upstream lo alimente

### 2.2 Nodo `Code - Validate Auto Reply Rules`

**Diagnostico breve**

Hoy no bloquea tres condiciones de alto riesgo:

- `manual_reply === true`
- `suppress_auto_reply === true`
- `whatsapp_window_open === false` salvo template

**Codigo actual relevante**

```javascript
if (data.tool_request?.required === true) {
  blocks.push({
    code: "tool_required",
    reason: `Tool ${data.tool_request.tool_name || "unknown"} must run before replying.`
  });
}
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $json || {};

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function boolOrNull(value) {
  if (value === true || value === 1 || value === "1" || value === "true") return true;
  if (value === false || value === 0 || value === "0" || value === "false") return false;
  return null;
}

const blocks = [];

const allowedAutoReplyActions = [
  "reply",
  "ask_missing_data"
];

const actionType = clean(data.decision?.action_type);
const confidence = Number(data.decision?.confidence ?? 0);
const riskLevel = clean(data.decision?.risk_level || "medium");
const messageText = clean(data.message?.text);
const channel = clean(data.message?.channel || "whatsapp");
const waId = clean(data.input_event?.wa_id || data.input_event?.phone_normalized);
const phoneNumberId = clean(data.input_event?.phone_number_id);
const templateRequired = data.message?.template_required === true;

const manualReply = boolOrNull(data.manual_reply) === true;
const suppressAutoReply = boolOrNull(data.suppress_auto_reply) === true;
const whatsappWindowOpen = boolOrNull(data.whatsapp_window_open);

if (!waId) {
  blocks.push({
    code: "missing_wa_id",
    reason: "No recipient wa_id or phone_normalized found."
  });
}

if (!phoneNumberId) {
  blocks.push({
    code: "missing_phone_number_id",
    reason: "Missing WhatsApp phone_number_id."
  });
}

if (data.safety?.blocked === true) {
  blocks.push({
    code: "safety_blocked",
    reason: data.safety.blocked_reason || "Safety blocked this response."
  });
}

if (data.decision?.requires_human === true) {
  blocks.push({
    code: "requires_human",
    reason: "Interaction requires human review."
  });
}

if (manualReply) {
  blocks.push({
    code: "manual_reply_active",
    reason: "A recent manual reply is active for this conversation."
  });
}

if (suppressAutoReply) {
  blocks.push({
    code: "auto_reply_suppressed",
    reason: "Upstream explicitly suppressed automatic reply."
  });
}

if (whatsappWindowOpen === false && templateRequired !== true) {
  blocks.push({
    code: "whatsapp_window_closed",
    reason: "WhatsApp reply window is closed and this message is not a template."
  });
}

if (data.decision?.allowed_to_auto_reply !== true) {
  blocks.push({
    code: "auto_reply_not_allowed",
    reason: "Agent did not authorize automatic reply."
  });
}

if (riskLevel === "high") {
  blocks.push({
    code: "high_risk",
    reason: "High-risk interactions cannot be auto-replied."
  });
}

if (!Number.isFinite(confidence) || confidence < 0.75) {
  blocks.push({
    code: "low_confidence",
    reason: "Confidence below 0.75."
  });
}

if (!allowedAutoReplyActions.includes(actionType)) {
  blocks.push({
    code: "invalid_auto_reply_action",
    reason: `Action type ${actionType || "empty"} is not allowed for auto-reply.`
  });
}

if (!messageText) {
  blocks.push({
    code: "missing_message_text",
    reason: "There is no message text to send."
  });
}

if (messageText.length > 4000) {
  blocks.push({
    code: "message_too_long",
    reason: "WhatsApp text exceeds 4000 characters."
  });
}

if (channel !== "whatsapp") {
  blocks.push({
    code: "unsupported_channel",
    reason: `Channel ${channel} is not supported.`
  });
}

if (data.tool_request?.required === true) {
  blocks.push({
    code: "tool_required",
    reason: `Tool ${data.tool_request.tool_name || "unknown"} must run before replying.`
  });
}

const allowedToSend = blocks.length === 0;

return [
  {
    json: {
      ...data,
      executor_validation: {
        mode: "real",
        allowed_to_send: allowedToSend,
        blocked: !allowedToSend,
        blocks,
        flags: {
          manual_reply: manualReply,
          suppress_auto_reply: suppressAutoReply,
          whatsapp_window_open: whatsappWindowOpen,
          template_required: templateRequired
        }
      }
    }
  }
];
```

**Inputs esperados**

- `manual_reply`
- `suppress_auto_reply`
- `whatsapp_window_open`
- `message.template_required`

**Outputs generados**

- nuevos codigos de bloqueo:
  - `manual_reply_active`
  - `auto_reply_suppressed`
  - `whatsapp_window_closed`
- `executor_validation.flags`

**Riesgos del cambio**

- van a aparecer mas bloqueos visibles en flujos donde antes salia reply sin respetar ownership humano o ventana

### 2.3 Nodo `Code - Build Executor Result` (`soporte minimo`)

**Diagnostico breve**

El resultado final hoy:

- vuelve a hardcodear `phone_number_id`
- no preserva flags de bloqueo
- no pasa `conversation_case_id` ni `active_case_key` al sender

**Codigo actual relevante**

```javascript
send_request: {
  channel: "whatsapp",
  send_prepared: allowed,
  recipient_phone: allowed ? recipientPhone : null,
  phone_number_id: data.input_event?.phone_number_id || "1030337916832905",
  text: allowed ? text : null,
  template_required: data.message?.template_required === true
}
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $json || {};
const allowed = data.executor_validation?.allowed_to_send === true;

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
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

const recipientPhone = normalizeChilePhone(
  data.input_event?.phone_normalized ||
  data.input_event?.wa_id ||
  data.customer_context?.phone ||
  data.customer_context?.phone_normalized
);

const text = clean(data.message?.text);
const flags = data.executor_validation?.flags || {};

return [
  {
    json: {
      executor: {
        name: "OPS_Response_Executor",
        version: "0.3.0",
        mode: "real"
      },

      result: {
        allowed_to_send: allowed,
        blocked: !allowed,
        blocks: data.executor_validation?.blocks || [],
        flags
      },

      send_request: {
        channel: "whatsapp",
        send_prepared: allowed,
        recipient_phone: allowed ? recipientPhone : null,
        phone_number_id: allowed ? (data.input_event?.phone_number_id || null) : null,
        text: allowed ? text : null,
        template_required: data.message?.template_required === true,
        conversation_case_id: data.conversation_case_id || null,
        active_case_key: data.active_case_key || null
      },

      conversation_case_id: data.conversation_case_id || null,
      active_case_key: data.active_case_key || null,
      manual_reply: flags.manual_reply === true,
      suppress_auto_reply: flags.suppress_auto_reply === true,
      whatsapp_window_open: flags.whatsapp_window_open,

      agent: data.agent,
      decision: data.decision,
      message: data.message,
      case_update: data.case_update,
      tool_request: data.tool_request,
      events: data.events,
      next_steps: data.next_steps,
      safety: data.safety,
      input_event: data.input_event,
      customer_context: data.customer_context,
      business_context: data.business_context,
      case_context: data.case_context,
      service_context: data.service_context,
      final_case: data.final_case,
      handoff_context: data.handoff_context,
      response_policy: data.response_policy,
      response_policy_guardrails: data.response_policy_guardrails,
      conversation_context: data.conversation_context,
      raw_agent_output: data.raw_agent_output
    }
  }
];
```

**Inputs esperados**

- salida de `Code - Validate Auto Reply Rules`

**Outputs generados**

- `send_request.phone_number_id` sin fallback silencioso
- flags preservados
- identidad de caso propagada al sender

**Riesgos del cambio**

- nodos downstream deben tolerar `phone_number_id = null` cuando el payload sea invalido

## 3. OPS_Case_Closer

### 3.1 Nodo `Code -  Return Close Result`

**Diagnostico breve**

Tiene dos problemas directos:

1. deja `source_closed = false` cuando no se requiere source queue
2. referencia `Code - No Source Update Needed`, pero el nodo exportado se llama `Cpde - No Source Update Needed`

El segundo punto hace que la rama "no source update needed" quede marcada como no ejecutada aunque haya corrido.

**Codigo actual relevante**

```javascript
const noSourceResult = safeNodeJson("Code - No Source Update Needed");

if (!["n8n_postventa_queue", "n8n_mantenciones_cardio_queue"].includes(sourceTable)) {
  sourceRouteOk = noSourceExecuted;
  sourceClosed = false;
}

const ok = Boolean(sourceRouteOk && sourceClosed && inboundLinked);
```

**Codigo completo corregido para pegar en n8n**

```javascript
const prepared = $("Code - Prepare Case Close").item.json || {};

function safeNodeJson(nodeName) {
  try {
    return $(nodeName).item.json || {};
  } catch (e) {
    return {
      _node_missing_or_not_executed: true,
      node: nodeName,
      error: e.message
    };
  }
}

function extractAffectedRows(obj) {
  if (!obj || typeof obj !== "object") return null;

  const directKeys = [
    "affectedRows",
    "changedRows",
    "rowsAffected",
    "affected_rows",
    "changed_rows"
  ];

  for (const key of directKeys) {
    if (obj[key] !== undefined && obj[key] !== null) {
      const n = Number(obj[key]);
      if (Number.isFinite(n)) return n;
    }
  }

  if (Array.isArray(obj)) {
    for (const item of obj) {
      const n = extractAffectedRows(item);
      if (n !== null) return n;
    }
  }

  for (const value of Object.values(obj)) {
    if (value && typeof value === "object") {
      const n = extractAffectedRows(value);
      if (n !== null) return n;
    }
  }

  return null;
}

const sourceTable = prepared.closer?.source_table || null;
const supportedSourceTables = [
  "n8n_postventa_queue",
  "n8n_mantenciones_cardio_queue"
];

const closeCaseResult = safeNodeJson("MySQL - Close Conversation Case");
const closeArmadosResult = safeNodeJson("MySQL - Close Source Armados");
const closeMantencionesResult = safeNodeJson("MySQL - Close Source Mantenciones");
const noSourceResult = safeNodeJson("Cpde - No Source Update Needed");
const linkInboundResult = safeNodeJson("MySQL - Link Inbound Message To Closed Case");

const affected = {
  conversation_case: extractAffectedRows(closeCaseResult),
  armados: extractAffectedRows(closeArmadosResult),
  mantenciones: extractAffectedRows(closeMantencionesResult),
  no_source: extractAffectedRows(noSourceResult),
  inbound_message: extractAffectedRows(linkInboundResult)
};

const closeCaseExecuted = !closeCaseResult._node_missing_or_not_executed;
const armadosExecuted = !closeArmadosResult._node_missing_or_not_executed;
const mantencionesExecuted = !closeMantencionesResult._node_missing_or_not_executed;
const noSourceExecuted = !noSourceResult._node_missing_or_not_executed;
const inboundLinkExecuted = !linkInboundResult._node_missing_or_not_executed;

const conversationClosed =
  closeCaseExecuted &&
  (
    affected.conversation_case === null
      ? true
      : Number(affected.conversation_case) >= 0
  );

const sourceUpdateRequired = supportedSourceTables.includes(sourceTable);

let sourceRouteOk = false;
let sourceClosed = false;
let sourceStatus = "unknown";

if (sourceTable === "n8n_postventa_queue") {
  sourceRouteOk = armadosExecuted && !mantencionesExecuted;
  sourceClosed = sourceRouteOk && (
    affected.armados === null
      ? true
      : Number(affected.armados) >= 0
  );
  sourceStatus = sourceClosed ? "updated" : "failed";
}

if (sourceTable === "n8n_mantenciones_cardio_queue") {
  sourceRouteOk = mantencionesExecuted && !armadosExecuted;
  sourceClosed = sourceRouteOk && (
    affected.mantenciones === null
      ? true
      : Number(affected.mantenciones) >= 0
  );
  sourceStatus = sourceClosed ? "updated" : "failed";
}

if (!sourceUpdateRequired) {
  sourceRouteOk = noSourceExecuted;
  sourceClosed = noSourceExecuted;
  sourceStatus = noSourceExecuted ? "not_required" : "route_mismatch";
}

const inboundLinkApplicable = inboundLinkExecuted;
const inboundLinked =
  !inboundLinkApplicable
    ? true
    : (
        affected.inbound_message === null
          ? true
          : Number(affected.inbound_message) >= 0
      );

const ok =
  conversationClosed &&
  (!sourceUpdateRequired || (sourceRouteOk && sourceClosed)) &&
  (!inboundLinkApplicable || inboundLinked);

let error = null;

if (!conversationClosed) {
  error = "conversation_case_not_closed";
} else if (sourceUpdateRequired && !(sourceRouteOk && sourceClosed)) {
  error = "required_source_update_failed";
} else if (inboundLinkApplicable && !inboundLinked) {
  error = "inbound_link_failed";
}

return [
  {
    json: {
      ok,
      workflow: "OPS_Case_Closer",
      version: "0.2.0",
      closed: ok,

      conversation_closed: conversationClosed,
      source_update_required: sourceUpdateRequired,
      source_closed: sourceClosed,
      source_route_ok: sourceRouteOk,
      source_status: sourceStatus,
      inbound_link_applicable: inboundLinkApplicable,
      inbound_linked: inboundLinked,

      close_reason: prepared.closer?.close_reason || null,
      final_action: prepared.closer?.final_action || null,
      wa_id: prepared.closer?.wa_id || null,
      provider_message_id: prepared.closer?.provider_message_id || null,
      conversation_message_id: prepared.closer?.conversation_message_id || null,

      case_id: prepared.closer?.case_id || null,
      active_case_key: prepared.closer?.active_case_key || null,
      source_table: prepared.closer?.source_table || null,
      source_id: prepared.closer?.source_id || null,
      service_code: prepared.closer?.service_code || null,
      id_order: prepared.closer?.id_order || null,
      id_customer: prepared.closer?.id_customer || null,
      invoice_number: prepared.closer?.invoice_number || null,

      suppress_mail: true,
      suppress_handoff: true,
      allowed_to_auto_reply: false,

      mysql_audit: {
        affected,
        executed: {
          close_case: closeCaseExecuted,
          armados: armadosExecuted,
          mantenciones: mantencionesExecuted,
          no_source: noSourceExecuted,
          link_inbound: inboundLinkExecuted
        },
        raw: {
          close_case: closeCaseResult,
          armados: closeArmadosResult,
          mantenciones: closeMantencionesResult,
          no_source: noSourceResult,
          link_inbound: linkInboundResult
        }
      },

      error
    }
  }
];
```

**Inputs esperados**

- salida de `Code - Prepare Case Close`
- resultados de las tres ramas SQL

**Outputs generados**

- `source_update_required`
- `source_status`
- `conversation_closed`
- `inbound_linked`
- `ok` sin falso negativo cuando no hay source queue requerida

**Riesgos del cambio**

- si el nombre del nodo typo `Cpde - No Source Update Needed` cambia despues, este codigo debe actualizar la referencia
- la validacion de `conversation_closed` sigue siendo tolerante si el driver no entrega `affectedRows`

## 4. OPS_Handoff_Manager

### 4.1 Nodo `Code - Decide Internal Notification`

**Diagnostico breve**

La politica actual considera cooldown, prioridad, cambio de area y `manual_reply`, pero no tiene veto duro por `suppress_mail`.

**Codigo actual relevante**

```javascript
let shouldNotify = false;
let reason = "no_internal_notification_needed";

if (caseWasCreated) {
  shouldNotify = true;
  reason = "new_handoff_case";
}
```

**Codigo completo corregido para pegar en n8n**

```javascript
const data = $json || {};

function clean(value) {
  if (value === null || value === undefined) return "";
  return String(value).trim();
}

function lower(value) {
  return clean(value).toLowerCase();
}

function asBool(value) {
  return value === true || value === 1 || value === "1" || value === "true";
}

function pickFirst(...values) {
  for (const value of values) {
    const v = clean(value);
    if (v) return v;
  }
  return "";
}

function priorityRank(value) {
  const v = lower(value);

  if (["urgent", "crítica", "critica", "critical"].includes(v)) return 4;
  if (["high", "alta"].includes(v)) return 3;
  if (["medium", "media", "normal"].includes(v)) return 2;
  if (["low", "baja"].includes(v)) return 1;

  return 0;
}

function parseChileDate(value) {
  if (!value) return null;

  const raw = String(value).trim();

  if (/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/.test(raw)) {
    return new Date(raw.replace(" ", "T") + "-04:00");
  }

  if (/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$/.test(raw)) {
    return new Date(raw + "-04:00");
  }

  const d = new Date(raw);
  return Number.isNaN(d.getTime()) ? null : d;
}

function minutesBetweenChile(fromValue, toValue) {
  const from = parseChileDate(fromValue);
  const to = parseChileDate(toValue);

  if (!from || !to) return null;

  return Math.floor((to.getTime() - from.getTime()) / 60000);
}

function findPreviousCase(data, finalCase) {
  if (data.previous_case && Object.keys(data.previous_case).length > 0) {
    return data.previous_case;
  }

  const candidates = [
    ...(data.business_context?.recent_cases || []),
    ...(data.raw_input?.business_context?.recent_cases || []),
    ...(data.raw_input?.raw_input?.business_context?.recent_cases || [])
  ];

  const finalId = finalCase.id || finalCase.conversation_case_id || data.case_lookup?.case_id || null;
  const finalWaId = finalCase.wa_id || data.input_event?.wa_id || data.input_event?.phone_normalized || "";

  const byId = candidates.find(c => finalId && Number(c.id) === Number(finalId));
  if (byId) return byId;

  const byPhone = candidates.find(c => finalWaId && String(c.wa_id) === String(finalWaId));
  if (byPhone) return byPhone;

  return {};
}

function hasRecentManualReply(data) {
  const messages = [
    ...(data.conversation_context?.last_messages || []),
    ...(data.raw_input?.conversation_context?.last_messages || []),
    ...(data.raw_input?.raw_input?.conversation_context?.last_messages || [])
  ];

  const inboundAt =
    data.input_event?.received_at ||
    data.raw_input?.input_event?.received_at ||
    null;

  if (!inboundAt) return false;

  const inboundDate = parseChileDate(inboundAt);
  if (!inboundDate) return false;

  return messages.some(m => {
    if (m.direction !== "outbound") return false;
    if (m.final_action !== "manual_reply") return false;

    const sentAt = parseChileDate(m.sent_at || m.created_at);
    if (!sentAt) return false;

    const diffMin = Math.floor((inboundDate.getTime() - sentAt.getTime()) / 60000);

    return diffMin >= 0 && diffMin <= 30;
  });
}

const finalCase = data.final_case || {};
const previousCase = findPreviousCase(data, finalCase);

const caseUpdate = data.case_update || {};
const inputEvent = data.input_event || {};
const handoffDecision = data.handoff_decision || data.handoff || {};
const decision = data.decision || {};
const safety = data.safety || {};

const suppressMail =
  data.suppress_mail === true ||
  finalCase.suppress_mail === true ||
  caseUpdate.suppress_mail === true;

const currentMessageText = lower(
  inputEvent.message_text ||
  inputEvent.text ||
  data.message?.text ||
  data.message_text
);

const currentDepartment = pickFirst(
  finalCase.department,
  caseUpdate.department,
  handoffDecision.handoff_department,
  "SAC"
);

const previousDepartment = pickFirst(previousCase.department);
const currentPriority = pickFirst(finalCase.priority, caseUpdate.priority, handoffDecision.priority, "normal");
const previousPriority = pickFirst(previousCase.priority);
const currentStatus = lower(pickFirst(finalCase.status, caseUpdate.status, "human_required"));
const previousStatus = lower(pickFirst(previousCase.status));

const caseId =
  finalCase.id ||
  finalCase.conversation_case_id ||
  data.existing_case_id ||
  data.case_lookup?.case_id ||
  null;

const previousNotificationSent = asBool(
  previousCase.notification_sent ?? finalCase.notification_sent
);

const previousNotificationAt =
  previousCase.notification_sent_at ||
  finalCase.notification_sent_at ||
  null;

const currentEventAt =
  inputEvent.received_at ||
  finalCase.updated_at ||
  null;

const minsSinceLastNotification = minutesBetweenChile(
  previousNotificationAt,
  currentEventAt
);

const caseWasCreated =
  data.case_was_created === true ||
  data.case_operation === "created";

const highRiskWords = [
  "reclamo",
  "garantía",
  "garantia",
  "devolución",
  "devolucion",
  "cambio",
  "dañado",
  "dañada",
  "defectuoso",
  "defectuosa",
  "malo",
  "mala experiencia",
  "sernac",
  "demanda",
  "abogado",
  "legal",
  "estafa",
  "fraude",
  "denuncia",
  "incumplimiento",
  "no responden",
  "pésimo",
  "pesimo"
];

const lowValueMessages = [
  "hola",
  "buenas",
  "buenas tardes",
  "buenos días",
  "buenos dias",
  "buenas noches",
  "ok",
  "okay",
  "ya",
  "dale",
  "???",
  "?",
  ".",
  "ayuda"
];

const hasHighRiskText = highRiskWords.some(w => currentMessageText.includes(w));
const isLowValueMessage = lowValueMessages.includes(currentMessageText);

const becameHumanRequired =
  !!previousStatus &&
  !["human_required", "waiting_human"].includes(previousStatus) &&
  ["human_required", "waiting_human"].includes(currentStatus);

const priorityEscalated =
  !!previousPriority &&
  priorityRank(currentPriority) > priorityRank(previousPriority);

const departmentChanged =
  !!previousDepartment &&
  !!currentDepartment &&
  previousDepartment !== currentDepartment;

const notificationExpired =
  minsSinceLastNotification === null ||
  minsSinceLastNotification >= 120;

const hasNewHighRisk =
  hasHighRiskText ||
  lower(decision.risk_level) === "high" ||
  lower(safety.blocked_reason).includes("high");

const recentManualReply = hasRecentManualReply(data);

let shouldNotify = false;
let reason = "no_internal_notification_needed";

if (suppressMail) {
  shouldNotify = false;
  reason = "suppressed_by_upstream";
} else if (caseWasCreated) {
  shouldNotify = true;
  reason = "new_handoff_case";
} else if (!previousNotificationSent) {
  shouldNotify = true;
  reason = "case_not_previously_notified";
} else if (recentManualReply) {
  shouldNotify = false;
  reason = "recent_manual_reply_suppresses_internal_notification";
} else if (becameHumanRequired && notificationExpired) {
  shouldNotify = true;
  reason = "case_became_human_required_after_cooldown";
} else if (priorityEscalated) {
  shouldNotify = true;
  reason = "priority_escalated";
} else if (departmentChanged) {
  shouldNotify = true;
  reason = "department_changed";
} else if (hasNewHighRisk && notificationExpired) {
  shouldNotify = true;
  reason = "new_high_risk_message_after_cooldown";
} else if (!isLowValueMessage && notificationExpired) {
  shouldNotify = true;
  reason = "notification_cooldown_expired";
}

if (
  !suppressMail &&
  isLowValueMessage &&
  previousNotificationSent &&
  !caseWasCreated &&
  !becameHumanRequired &&
  !priorityEscalated &&
  !departmentChanged &&
  !hasNewHighRisk
) {
  shouldNotify = false;
  reason = "low_value_message_already_notified";
}

return [
  {
    json: {
      ...data,
      previous_case_used_for_notification_policy: previousCase,
      internal_notification_policy: {
        should_notify: shouldNotify,
        reason,
        cooldown_minutes: 120,
        suppress_mail: suppressMail,

        case_id: caseId,
        case_was_created: caseWasCreated,

        previous_notification_sent: previousNotificationSent,
        previous_notification_at: previousNotificationAt,
        current_event_at: currentEventAt,
        minutes_since_last_notification: minsSinceLastNotification,

        previous_status: previousStatus || null,
        current_status: currentStatus || null,
        became_human_required: becameHumanRequired,

        previous_department: previousDepartment || null,
        current_department: currentDepartment || null,
        department_changed: departmentChanged,

        previous_priority: previousPriority || null,
        current_priority: currentPriority || null,
        priority_escalated: priorityEscalated,

        current_message_text: currentMessageText,
        is_low_value_message: isLowValueMessage,
        has_high_risk_text: hasHighRiskText,
        has_new_high_risk: hasNewHighRisk,

        recent_manual_reply: recentManualReply
      }
    }
  }
];
```

**Inputs esperados**

- `final_case`
- `case_update`
- `input_event`
- historial reciente

**Outputs generados**

- `internal_notification_policy.should_notify = false` con `reason = "suppressed_by_upstream"` cuando corresponde
- `internal_notification_policy.suppress_mail`

**Riesgos del cambio**

- si algun flujo dependia de avisos internos pese a `suppress_mail = true`, esos correos van a desaparecer

## Resumen de impacto

### P0 cubiertos

- trazabilidad outbound con `conversation_case_id`
- eliminacion de update ambiguo por `wa_id` solo
- URL Meta dinamica por `phone_number_id`
- correccion de falso negativo en cierres sin source queue requerida

### P1 cubiertos

- bloqueo por `manual_reply`
- bloqueo por `suppress_auto_reply`
- bloqueo por `whatsapp_window_open = false` salvo template
- veto duro por `suppress_mail`

## Riesgos residuales que quedan fuera del sprint

- si upstream no entrega `whatsapp_window_open`, el bloqueo de ventana no sera total
- si upstream no entrega `active_case_key`, algunas respuestas seguiran usando estrategias 3 o 4
- no se corrigen todavia contradicciones de Router/agentes/policy
- no se corrige todavia gobierno de prompts ni observabilidad global
