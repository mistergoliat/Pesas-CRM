# Patch plan Fase A + Fase B parcial

Base: [case_identity_lifecycle_design.md](./case_identity_lifecycle_design.md)

Alcance de esta etapa:

- Fase A de DB en `n8n_conversation_cases`
- Fase B parcial solo en `OPS_Handoff_Manager`

Fuera de alcance en esta etapa:

- `WA_01_Context_Resolver`
- `OPS_Response_Executor_SendWhatsApp`
- `OPS_Case_Closer`
- workflows HUB
- `UNIQUE(active_scope_key)`
- eliminación de `active_case_key`
- upsert como regla de negocio

## 1. Wiring propuesto en OPS_Handoff_Manager

Cambios mínimos de flujo:

1. Insertar `Code - Build Case Identity` inmediatamente después de `Code - Classify Handoff`
2. Conectar `Code - Build Case Identity` a `MySQL - Get Existing Active Case`
3. Mantener `IF - Case Exists`
4. Mantener la rama falsa hacia `Code - Generate Case Token`
5. Hacer que `Code - Prepare Create Case Query` lea identidad desde `Code - Build Case Identity`
6. Ajustar `MySQL - Get Final Case` para poder devolver columnas nuevas y tener fallback por `case_scope_key`

Objetivo:

- resolver caso antes de crear
- dejar de crear `active_case_key = wa_id|service_code|open`
- persistir nueva identidad sin romper compatibilidad legacy

## 2. SQL completo de migración Fase A

### 2.1 DDL

```sql
ALTER TABLE n8n_conversation_cases
  ADD COLUMN customer_key VARCHAR(191) NULL AFTER active_case_key,
  ADD COLUMN case_scope_key VARCHAR(512) NULL AFTER customer_key,
  ADD COLUMN case_thread_key VARCHAR(191) NULL AFTER case_scope_key,
  ADD COLUMN case_topic VARCHAR(64) NULL AFTER case_thread_key,
  ADD COLUMN lifecycle_status VARCHAR(40) NULL AFTER case_topic,
  ADD COLUMN opened_at DATETIME NULL AFTER lifecycle_status,
  ADD COLUMN reopened_at DATETIME NULL AFTER opened_at,
  ADD COLUMN last_reopened_from_case_id BIGINT NULL AFTER reopened_at,
  ADD COLUMN active_scope_key VARCHAR(512) NULL AFTER last_reopened_from_case_id;

CREATE INDEX idx_n8n_cases_customer_key
  ON n8n_conversation_cases (customer_key);

CREATE INDEX idx_n8n_cases_case_scope_key
  ON n8n_conversation_cases (case_scope_key(191));

CREATE INDEX idx_n8n_cases_case_thread_key
  ON n8n_conversation_cases (case_thread_key);

CREATE INDEX idx_n8n_cases_case_topic
  ON n8n_conversation_cases (case_topic);

CREATE INDEX idx_n8n_cases_lifecycle_status
  ON n8n_conversation_cases (lifecycle_status);

CREATE INDEX idx_n8n_cases_active_scope_key
  ON n8n_conversation_cases (active_scope_key(191));

CREATE INDEX idx_n8n_cases_source_lifecycle
  ON n8n_conversation_cases (source_table, source_id, lifecycle_status);

CREATE INDEX idx_n8n_cases_order_service_lifecycle
  ON n8n_conversation_cases (id_order, service_code, lifecycle_status);

CREATE INDEX idx_n8n_cases_customer_service_topic_lifecycle
  ON n8n_conversation_cases (customer_key, service_code, case_topic, lifecycle_status);
```

### 2.2 Backfill básico

No backfillear `case_scope_key` todavía.

```sql
UPDATE n8n_conversation_cases
SET customer_key = CASE
  WHEN customer_key IS NOT NULL AND customer_key <> '' THEN customer_key
  WHEN id_customer IS NOT NULL AND id_customer > 0 THEN CONCAT('prestashop:', id_customer)
  WHEN wa_id IS NOT NULL AND wa_id <> '' THEN CONCAT('wa:', wa_id)
  ELSE NULL
END
WHERE customer_key IS NULL OR customer_key = '';

UPDATE n8n_conversation_cases
SET lifecycle_status = CASE
  WHEN lifecycle_status IS NOT NULL AND lifecycle_status <> '' THEN lifecycle_status
  WHEN status IN ('human_required', 'waiting_human') THEN 'waiting_human'
  WHEN status IN ('pending', 'waiting_customer') THEN 'waiting_customer'
  WHEN status IN ('open', 'new') THEN 'active'
  WHEN status IN ('closed', 'resolved', 'resuelto', 'cerrado', 'rechazado', 'rejected') THEN 'closed'
  WHEN status IN ('archived') THEN 'archived'
  ELSE 'active'
END
WHERE lifecycle_status IS NULL OR lifecycle_status = '';

UPDATE n8n_conversation_cases
SET opened_at = COALESCE(
  opened_at,
  first_message_at,
  created_at
)
WHERE opened_at IS NULL;
```

### 2.3 Opcional pero recomendable antes de Fase B

Diagnóstico de longitud legacy:

```sql
SELECT
  COLUMN_NAME,
  DATA_TYPE,
  CHARACTER_MAXIMUM_LENGTH
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME = 'n8n_conversation_cases'
  AND COLUMN_NAME IN ('active_case_key', 'customer_key', 'case_scope_key', 'active_scope_key');
```

Motivo:

- en esta fase se propone escribir `active_case_key = case_scope_key` para compatibilidad
- conviene confirmar que `active_case_key` soporta el tamaño esperado

## 3. Nodo nuevo: Code - Build Case Identity

Ubicación:

- después de `Code - Classify Handoff`

Código completo:

```javascript
const data = $json || {};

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

function normalizeDepartment(value, serviceCode) {
  const v = lower(value);
  if (v === "postventa") return "Postventa";
  if (v === "ventas" || v === "venta") return "Ventas";
  if (v === "sac") return "SAC";
  if (serviceCode.startsWith("postventa_")) return "Postventa";
  return "SAC";
}

function resolveCaseTopic(input) {
  const haystack = [
    input.caseType,
    input.serviceCode,
    input.caseOriginType,
    input.messageText,
    input.actionType
  ]
    .map(slug)
    .filter(Boolean)
    .join(" ");

  if (
    haystack.includes("reclamo") ||
    haystack.includes("complaint") ||
    haystack.includes("sernac") ||
    haystack.includes("molesto")
  ) return "reclamo";

  if (
    haystack.includes("garantia") ||
    haystack.includes("warranty")
  ) return "garantia";

  if (
    haystack.includes("devolucion") ||
    haystack.includes("cambio") ||
    haystack.includes("reembolso")
  ) return "devolucion";

  if (
    haystack.includes("postventa_mantencion") ||
    haystack.includes("mantencion")
  ) return "mantencion";

  if (
    haystack.includes("postventa_armado") ||
    haystack.includes("armado") ||
    haystack.includes("instalacion")
  ) return "armado";

  if (
    haystack.includes("cotizacion") ||
    haystack.includes("quote") ||
    haystack.includes("precio")
  ) return "cotizacion";

  if (
    haystack.includes("pedido") ||
    haystack.includes("order") ||
    haystack.includes("seguimiento")
  ) return "pedido";

  if (
    haystack.includes("despacho") ||
    haystack.includes("envio") ||
    haystack.includes("delivery")
  ) return "despacho";

  if (
    haystack.includes("pago") ||
    haystack.includes("transferencia") ||
    haystack.includes("factura")
  ) return "pago";

  if (
    haystack.includes("handoff_to_human") ||
    haystack.includes("human_review")
  ) return "contacto_humano";

  return "consulta_general";
}

function normalizeLifecycleStatus(value) {
  const v = slug(value);
  if (v === "waiting_human" || v === "human_required") return "waiting_human";
  if (v === "waiting_customer" || v === "pending") return "waiting_customer";
  if (v === "closed" || v === "resolved" || v === "resuelto" || v === "cerrado") return "closed";
  if (v === "archived") return "archived";
  return "active";
}

const inputEvent = data.input_event || {};
const customer = data.customer_context || {};
const service = data.service_context || {};
const caseContext = data.case_context || {};
const caseUpdate = data.case_update || {};
const decision = data.decision || {};

const waId = normalizeChilePhone(
  pickFirstText(
    inputEvent.wa_id,
    inputEvent.phone_normalized,
    customer.phone,
    customer.phone_normalized,
    caseContext.wa_id
  )
);

const phoneNormalized = normalizeChilePhone(
  pickFirstText(
    inputEvent.phone_normalized,
    inputEvent.wa_id,
    customer.phone_normalized,
    customer.phone,
    caseContext.wa_id
  )
);

const idCustomer = pickFirstNumber(
  caseUpdate.id_customer,
  service.id_customer,
  caseContext.id_customer,
  customer.id_customer
);

const idOrder = pickFirstNumber(
  caseUpdate.id_order,
  service.id_order,
  caseContext.id_order,
  customer.last_order_id,
  customer.id_order
);

const sourceTable = pickFirstText(
  caseUpdate.source_table,
  service.source_table,
  caseContext.source_table
);

const sourceId = pickFirstNumber(
  caseUpdate.source_id,
  service.source_id,
  caseContext.source_id
);

const serviceCode = normalizeServiceCode(
  pickFirstText(
    caseUpdate.service_code,
    service.service_code,
    service.dominant_service,
    caseContext.service_code,
    "organic_whatsapp"
  )
);

const caseOriginType = normalizeCaseOriginType(
  pickFirstText(
    caseUpdate.case_origin_type,
    service.case_origin_type,
    caseContext.case_origin_type
  ),
  serviceCode,
  sourceTable
);

const caseType = pickFirstText(
  caseUpdate.case_type,
  caseContext.case_type,
  service.dominant_service,
  "consulta_general"
);

const messageText = pickFirstText(
  inputEvent.message_text,
  data.message?.text
);

const actionType = pickFirstText(
  decision.action_type,
  data.final_action,
  "handoff_to_human"
);

const explicitCaseId = pickFirstNumber(
  caseContext.case_id,
  caseContext.id,
  data.case_id,
  data.conversation_case_id,
  data.final_case?.id,
  data.final_case?.conversation_case_id
);

const threadBucket = buildDateBucket(
  pickFirstText(
    inputEvent.received_at,
    inputEvent.timestamp
  )
);

const caseTopic = resolveCaseTopic({
  caseType,
  serviceCode,
  caseOriginType,
  messageText,
  actionType
});

const lifecycleStatus = normalizeLifecycleStatus(
  pickFirstText(
    caseUpdate.status,
    "waiting_human"
  )
);

let customerKey = null;
if (idCustomer) {
  customerKey = `prestashop:${idCustomer}`;
} else if (waId) {
  customerKey = `wa:${waId}`;
} else {
  const email = lower(
    pickFirstText(customer.email, service.customer_detail?.email, caseContext.email)
  );

  if (email) {
    customerKey = `email:${email}`;
  } else if (phoneNormalized) {
    customerKey = `phone:${phoneNormalized}`;
  }
}

const normalizedSourceTable = slug(sourceTable);
const threadSegment = `thread:${threadBucket}`;

let caseThreadKey = threadSegment;
if (sourceTable && sourceId) {
  caseThreadKey = `source:${normalizedSourceTable}:${sourceId}:${threadBucket}`;
} else if (idOrder) {
  caseThreadKey = `order:${idOrder}:${threadBucket}`;
}

let caseScopeKey = "";
if (sourceTable && sourceId) {
  caseScopeKey = [
    customerKey,
    serviceCode,
    "queue",
    normalizedSourceTable,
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
    threadSegment
  ].join("|");
}

const activeScopeKey = ["active", "waiting_customer", "waiting_human"].includes(lifecycleStatus)
  ? caseScopeKey
  : null;

const legacyActiveCaseKey = caseScopeKey;
const windowHours = 72;

return [
  {
    json: {
      ...data,
      case_identity: {
        customer_key: customerKey,
        case_scope_key: caseScopeKey,
        case_thread_key: caseThreadKey,
        case_topic: caseTopic,
        lifecycle_status: lifecycleStatus,
        opened_at_source: pickFirstText(inputEvent.received_at, inputEvent.timestamp) || null,
        reopened_at: null,
        last_reopened_from_case_id: null,
        active_scope_key: activeScopeKey,
        legacy_active_case_key: legacyActiveCaseKey,
        thread_bucket: threadBucket,
        taxonomy_version: "phase_b_v1"
      },
      case_lookup: {
        explicit_case_id: explicitCaseId,
        customer_key: customerKey,
        case_scope_key: caseScopeKey,
        case_thread_key: caseThreadKey,
        case_topic: caseTopic,
        lifecycle_status: lifecycleStatus,
        active_scope_key: activeScopeKey,
        service_code: serviceCode,
        case_origin_type: caseOriginType,
        source_table: sourceTable || null,
        source_id: sourceId || null,
        id_order: idOrder || null,
        id_customer: idCustomer || null,
        thread_bucket: threadBucket,
        window_hours: windowHours
      },
      case_update: {
        ...caseUpdate,
        department: normalizeDepartment(caseUpdate.department, serviceCode),
        service_code: serviceCode,
        case_origin_type: caseOriginType,
        case_type: caseType,
        status: "human_required"
      },
      input_event: {
        ...inputEvent,
        wa_id: waId,
        phone_normalized: phoneNormalized
      },
      active_case_key: legacyActiveCaseKey
    }
  }
];
```

Notas:

- `case_topic` sale de una taxonomía cerrada
- `active_case_key` se mantiene solo como espejo legacy de `case_scope_key`
- ya no se crea `wa_id|service_code|open`

## 4. Query completa: MySQL - Get Existing Active Case

Reemplazo completo:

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
  message_count,
  notification_sent,
  notification_sent_at,
  case_view_token,
  created_at,
  updated_at,
  CASE
    WHEN
      id = {{ $json.case_lookup?.explicit_case_id || "NULL" }}
      AND {{ $json.case_lookup?.explicit_case_id ? "1" : "0" }} = 1
    THEN 1
    WHEN
      source_table = '{{ ($json.case_lookup?.source_table || "").replace(/'/g, "''") }}'
      AND source_id = {{ $json.case_lookup?.source_id || "NULL" }}
      AND {{ ($json.case_lookup?.source_table && $json.case_lookup?.source_id) ? "1" : "0" }} = 1
    THEN 2
    WHEN
      id_order = {{ $json.case_lookup?.id_order || "NULL" }}
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND {{ ($json.case_lookup?.id_order && $json.case_lookup?.service_code) ? "1" : "0" }} = 1
    THEN 3
    WHEN
      case_scope_key = '{{ ($json.case_lookup?.case_scope_key || "").replace(/'/g, "''") }}'
      AND {{ $json.case_lookup?.case_scope_key ? "1" : "0" }} = 1
    THEN 4
    WHEN
      customer_key = '{{ ($json.case_lookup?.customer_key || "").replace(/'/g, "''") }}'
      AND service_code = '{{ ($json.case_lookup?.service_code || "").replace(/'/g, "''") }}'
      AND case_topic = '{{ ($json.case_lookup?.case_topic || "").replace(/'/g, "''") }}'
      AND COALESCE(opened_at, last_message_at, updated_at, created_at) >= DATE_SUB(
        CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
        INTERVAL {{ $json.case_lookup?.window_hours || 72 }} HOUR
      )
      AND {{ ($json.case_lookup?.customer_key && $json.case_lookup?.service_code && $json.case_lookup?.case_topic) ? "1" : "0" }} = 1
    THEN 5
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
  AND
  (
    (
      id = {{ $json.case_lookup?.explicit_case_id || "NULL" }}
      AND {{ $json.case_lookup?.explicit_case_id ? "1" : "0" }} = 1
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
  CASE
    WHEN COALESCE(
      NULLIF(lifecycle_status, ''),
      CASE
        WHEN status IN ('human_required', 'waiting_human') THEN 'waiting_human'
        WHEN status IN ('pending', 'waiting_customer') THEN 'waiting_customer'
        WHEN status IN ('open', 'new') THEN 'active'
        WHEN status IN ('closed', 'resolved', 'resuelto', 'cerrado', 'rechazado', 'rejected') THEN 'closed'
        WHEN status = 'archived' THEN 'archived'
        ELSE 'active'
      END
    ) = 'waiting_human' THEN 1
    WHEN COALESCE(
      NULLIF(lifecycle_status, ''),
      CASE
        WHEN status IN ('human_required', 'waiting_human') THEN 'waiting_human'
        WHEN status IN ('pending', 'waiting_customer') THEN 'waiting_customer'
        WHEN status IN ('open', 'new') THEN 'active'
        WHEN status IN ('closed', 'resolved', 'resuelto', 'cerrado', 'rechazado', 'rejected') THEN 'closed'
        WHEN status = 'archived' THEN 'archived'
        ELSE 'active'
      END
    ) = 'active' THEN 2
    ELSE 3
  END,
  updated_at DESC,
  id DESC
LIMIT 1;
```

Qué resuelve:

- `case_id` explícito primero
- luego `source_table + source_id`
- luego `id_order + service_code`
- luego `case_scope_key`
- luego `customer_key + service_code + case_topic + ventana temporal`

Qué evita:

- resolver por `wa_id` solamente

## 5. Código completo: Code - Prepare Create Case Query

Reemplazo completo:

```javascript
const identityData = $("Code - Build Case Identity").item.json || {};
const tokenData = $json || {};

const data = {
  ...identityData,
  ...tokenData
};

function sqlString(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  return `'${String(value).replace(/\\/g, "\\\\").replace(/'/g, "''")}'`;
}

function sqlNumber(value) {
  if (value === null || value === undefined || value === "") return "NULL";
  const n = Number(value);
  if (Number.isNaN(n)) return "NULL";
  return String(n);
}

function clean(value) {
  return String(value || "").trim();
}

const inputEvent = data.input_event || {};
const customer = data.customer_context || {};
const caseUpdate = data.case_update || {};
const handoffDecision = data.handoff_decision || {};
const caseIdentity = data.case_identity || {};

const waId = clean(inputEvent.wa_id || inputEvent.phone_normalized || customer.phone);
const phoneNumberId = clean(inputEvent.phone_number_id);
const contactName = clean(
  inputEvent.contact_name ||
  customer.full_name ||
  customer.name ||
  ""
);

const serviceCode = clean(caseUpdate.service_code || "organic_whatsapp");
const caseOriginType = clean(caseUpdate.case_origin_type || "organic_whatsapp");
const department = clean(handoffDecision.handoff_department || caseUpdate.department || "SAC");
const priority = clean(handoffDecision.priority || caseUpdate.priority || "normal");
const caseType = clean(caseUpdate.case_type || caseIdentity.case_topic || "consulta_general");

const sourceTable = clean(caseUpdate.source_table) || null;
const sourceId = caseUpdate.source_id ?? null;
const idOrder = caseUpdate.id_order ?? null;
const idCustomer = caseUpdate.id_customer ?? customer.id_customer ?? null;
const invoiceNumber = caseUpdate.invoice_number ?? null;

const firstMessageId = inputEvent.provider_message_id || null;
const lastMessageId = inputEvent.provider_message_id || null;

const customerKey = caseIdentity.customer_key || null;
const caseScopeKey = caseIdentity.case_scope_key || null;
const caseThreadKey = caseIdentity.case_thread_key || null;
const caseTopic = caseIdentity.case_topic || "consulta_general";
const lifecycleStatus = caseIdentity.lifecycle_status || "waiting_human";
const activeScopeKey = caseIdentity.active_scope_key || null;
const legacyActiveCaseKey = caseIdentity.legacy_active_case_key || caseScopeKey || null;

const openedAt = inputEvent.received_at
  ? sqlString(inputEvent.received_at)
  : "CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')";

const query = `
INSERT INTO n8n_conversation_cases (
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
  message_count,
  notification_sent,
  first_message_at,
  last_message_at,
  created_at,
  updated_at,
  case_view_token
)
VALUES (
  ${sqlString(legacyActiveCaseKey)},
  ${sqlString(customerKey)},
  ${sqlString(caseScopeKey)},
  ${sqlString(caseThreadKey)},
  ${sqlString(caseTopic)},
  ${sqlString(lifecycleStatus)},
  ${openedAt},
  NULL,
  NULL,
  ${sqlString(activeScopeKey)},
  ${sqlString(waId)},
  ${sqlString(contactName)},
  ${sqlString(phoneNumberId)},
  'whatsapp',
  'meta',
  ${sqlString(department)},
  'human_required',
  ${sqlString(priority)},
  ${sqlString(serviceCode)},
  ${sqlString(caseOriginType)},
  ${sqlString(sourceTable)},
  ${sqlNumber(sourceId)},
  ${sqlNumber(idOrder)},
  ${sqlNumber(idCustomer)},
  ${sqlNumber(invoiceNumber)},
  ${sqlString(firstMessageId)},
  ${sqlString(lastMessageId)},
  ${sqlString(caseType)},
  ${sqlString(caseType)},
  ${sqlString(data.decision?.action_type || "handoff_to_human")},
  1,
  0,
  1,
  0,
  ${openedAt},
  ${openedAt},
  CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
  CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'),
  ${sqlString(data.generated_case_view_token)}
);
`;

return [
  {
    json: {
      ...data,
      create_case_query: query,
      case_lookup: {
        ...(data.case_lookup || {}),
        customer_key: customerKey,
        case_scope_key: caseScopeKey,
        case_thread_key: caseThreadKey,
        case_topic: caseTopic,
        lifecycle_status: lifecycleStatus,
        active_scope_key: activeScopeKey,
        case_view_token: data.generated_case_view_token
      }
    }
  }
];
```

## 6. Query completa: MySQL - Get Final Case

Reemplazo completo:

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
  message_count,
  notification_sent,
  notification_sent_at,
  case_view_token,
  created_at,
  updated_at
FROM n8n_conversation_cases
WHERE
  (
    id = {{ $json.existing_case_id || "NULL" }}
    AND {{ $json.existing_case_id ? "1" : "0" }} = 1
  )
  OR
  (
    case_view_token = '{{ ($json.case_lookup?.case_view_token || "").replace(/'/g, "''") }}'
    AND '{{ ($json.case_lookup?.case_view_token || "").replace(/'/g, "''") }}' <> ''
  )
  OR
  (
    case_scope_key = '{{ ($json.case_lookup?.case_scope_key || "").replace(/'/g, "''") }}'
    AND {{ $json.case_lookup?.case_scope_key ? "1" : "0" }} = 1
    AND COALESCE(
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
  )
ORDER BY
  CASE
    WHEN
      id = {{ $json.existing_case_id || "NULL" }}
      AND {{ $json.existing_case_id ? "1" : "0" }} = 1
    THEN 1
    WHEN
      case_view_token = '{{ ($json.case_lookup?.case_view_token || "").replace(/'/g, "''") }}'
      AND '{{ ($json.case_lookup?.case_view_token || "").replace(/'/g, "''") }}' <> ''
    THEN 2
    WHEN
      case_scope_key = '{{ ($json.case_lookup?.case_scope_key || "").replace(/'/g, "''") }}'
      AND {{ $json.case_lookup?.case_scope_key ? "1" : "0" }} = 1
    THEN 3
    ELSE 99
  END,
  updated_at DESC,
  id DESC
LIMIT 1;
```

Motivo del fallback por `case_scope_key`:

- mantiene robustez si en el create path hay recuperación por scope activo
- no depende solo de `case_view_token`

## 7. Qué queda igual en esta etapa

- `active_case_key` sigue existiendo
- `status` sigue usándose como columna legacy
- `Code - Prepare Update Existing Case Query` queda sin tocar en esta etapa
- no se introduce `UNIQUE(active_scope_key)`
- no se introduce reapertura estructural todavía

Deuda explícita:

- el path de update de caso existente todavía no backfillea `case_scope_key`, `case_thread_key`, `case_topic`, `active_scope_key` en casos viejos
- eso se puede abordar en la siguiente iteración de Fase B

## 8. Test plan mínimo con 8 casos

### Caso 1: `conversation_case_id` explícito

Input:

- `case_context.case_id` presente

Esperado:

- `MySQL - Get Existing Active Case` resuelve por prioridad 1
- no se crea caso nuevo

### Caso 2: match por `source_table + source_id`

Input:

- `source_table = n8n_postventa_queue`
- `source_id` presente
- mismo cliente con múltiples casos históricos

Esperado:

- resuelve por prioridad 2
- no importa que `wa_id` tenga otros casos

### Caso 3: match por `id_order + service_code`

Input:

- sin `source_id`
- `id_order` presente
- `service_code = postventa_mantencion`

Esperado:

- resuelve por prioridad 3

### Caso 4: match por `case_scope_key`

Input:

- caso ya migrado con `case_scope_key`
- sin `source_id`
- sin `id_order`

Esperado:

- resuelve por prioridad 4

### Caso 5: orgánico por `customer_key + service_code + case_topic + ventana`

Input:

- sin `source_table`
- sin `id_order`
- `case_topic = consulta_general`
- mismo cliente dentro de 72h

Esperado:

- resuelve por prioridad 5

### Caso 6: orgánico fuera de ventana

Input:

- mismo `customer_key`
- mismo `service_code`
- mismo `case_topic`
- último caso fuera de 72h

Esperado:

- no hay match
- se crea caso nuevo
- `case_scope_key` usa `thread:YYYYMMDD`

### Caso 7: dos casos del mismo cliente, servicios distintos

Input:

- mismo `customer_key`
- uno `postventa_armado`
- otro `organic_whatsapp`

Esperado:

- no colisionan
- `case_scope_key` distinto
- `active_case_key` legacy distinto

### Caso 8: caso cerrado legacy con mismo `wa_id`

Input:

- caso viejo cerrado con `active_case_key` legacy
- nuevo inbound del mismo teléfono

Esperado:

- no se intenta reusar por `wa_id`
- si no matchea por reglas 1-5, se crea caso nuevo
- no se vuelve a generar `wa_id|service_code|open`

## 9. Riesgos puntuales de esta etapa

- si `active_case_key` es demasiado corto para reflejar `case_scope_key`, habrá que ampliar esa columna antes de producción
- mientras `Code - Prepare Update Existing Case Query` siga legacy, los casos existentes pueden continuar sin completar identidad nueva
- `case_topic` depende de taxonomía controlada; si aparece un dominio nuevo no mapeado, caerá a `consulta_general`
- la ventana temporal de 72h para orgánico es una política; debe validarse operativamente antes de producción

## 10. Resultado esperado de esta fase

Al terminar esta fase, `OPS_Handoff_Manager` debería:

- resolver casos con identidad más fuerte antes de crear
- crear nuevos casos con:
  - `customer_key`
  - `case_scope_key`
  - `case_thread_key`
  - `case_topic`
  - `lifecycle_status`
  - `opened_at`
  - `active_scope_key`
- mantener `active_case_key` solo como compatibilidad
- dejar de producir casos nuevos con `wa_id|service_code|open`
