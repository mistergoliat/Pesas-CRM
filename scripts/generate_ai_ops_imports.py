import json
import pathlib
import uuid
from copy import deepcopy


ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "workflow_imports"
OUT_DIR.mkdir(exist_ok=True)


def uid() -> str:
    return str(uuid.uuid4())


AI_OPS_HTML_CODE = r"""const hubBaseUrl = "https://n8n.pesaschile.cl/webhook/hub";
const aiOpsUrl = `${hubBaseUrl}/ai-ops`;

const summary = $items("AI KPI Summary")[0]?.json || {};
const modelRows = $items("AI Requests by Model").map(i => i.json || {});
const agentRows = $items("AI Agent Performance").map(i => i.json || {});
const dayRows = $items("AI Tokens by Day").map(i => i.json || {});
const caseRows = $items("AI Cases by Activity").map(i => i.json || {});
const riskRows = $items("AI Recent Risks").map(i => i.json || {});
const outboundRows = $items("AI Recent Outbound").map(i => i.json || {});

// Pricing configurable. Valores cargados con referencia oficial DeepSeek API docs
// y usando input cache miss como aproximacion conservadora.
const PRICE_MAP = {
  deepseek: {
    "deepseek-chat": { input: 0.27, output: 1.10, label: "DeepSeek chat" },
    "deepseek-reasoner": { input: 0.55, output: 2.19, label: "DeepSeek reasoner" }
  }
};

function esc(value) {
  if (value === null || value === undefined) return "";
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function num(value) {
  const n = Number(value || 0);
  return Number.isFinite(n) ? n : 0;
}

function n(value) {
  return num(value).toLocaleString("es-CL");
}

function fmtDate(value) {
  if (!value) return "-";
  return String(value).replace("T", " ").slice(0, 19);
}

function fmtMoney(value) {
  const amount = num(value);
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 4
  }).format(amount);
}

function caseUrl(token) {
  return token ? `${hubBaseUrl}/case?token=${encodeURIComponent(token)}` : "#";
}

function getPrice(provider, modelName) {
  const p = String(provider || "").toLowerCase();
  const m = String(modelName || "").toLowerCase();
  return PRICE_MAP[p]?.[m] || null;
}

const pricedModels = modelRows.map(row => {
  const price = getPrice(row.provider, row.model_name);
  const inputToday = num(row.input_tokens_today);
  const outputToday = num(row.output_tokens_today);
  const input30d = num(row.input_tokens_30d);
  const output30d = num(row.output_tokens_30d);

  const estimatedCostToday = price
    ? ((inputToday / 1000000) * price.input) + ((outputToday / 1000000) * price.output)
    : 0;

  const estimatedCost30d = price
    ? ((input30d / 1000000) * price.input) + ((output30d / 1000000) * price.output)
    : 0;

  return {
    ...row,
    estimated_cost_today: estimatedCostToday,
    estimated_cost_30d: estimatedCost30d,
    pricing_found: !!price
  };
});

const estimatedCostToday = pricedModels.reduce((acc, row) => acc + num(row.estimated_cost_today), 0);
const estimatedCost30d = pricedModels.reduce((acc, row) => acc + num(row.estimated_cost_30d), 0);
const pricedCoverage = pricedModels.length
  ? pricedModels.filter(r => r.pricing_found).length / pricedModels.length
  : 0;

function metricCard(label, value, hint, tone = "") {
  return `
    <div class="metric-card ${tone}">
      <div class="metric-label">${esc(label)}</div>
      <div class="metric-value">${esc(value)}</div>
      <div class="metric-hint">${esc(hint)}</div>
    </div>
  `;
}

function maxOf(rows, key) {
  const vals = rows.map(r => num(r[key]));
  const max = Math.max(0, ...vals);
  return max || 1;
}

function barRows(rows, labelKey, valueKey, extraTextFn = null) {
  if (!rows.length) return `<div class="empty">Sin datos disponibles.</div>`;
  const max = maxOf(rows, valueKey);
  return rows.map(r => {
    const value = num(r[valueKey]);
    const width = Math.max(2, Math.round((value / max) * 100));
    const extra = extraTextFn ? extraTextFn(r) : "";
    return `
      <div class="bar-row">
        <div class="bar-head">
          <strong>${esc(r[labelKey] || "-")}</strong>
          <span>${esc(n(value))}</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:${width}%"></div></div>
        ${extra ? `<div class="bar-sub">${extra}</div>` : ""}
      </div>
    `;
  }).join("");
}

const modelTableRows = pricedModels.length
  ? pricedModels.map(row => `
      <tr>
        <td><strong>${esc(row.model_name)}</strong><div class="muted">${esc(row.provider)}</div></td>
        <td>${esc(n(row.requests_today))}</td>
        <td>${esc(n(row.requests_30d))}</td>
        <td>${esc(n(row.total_tokens_today))}</td>
        <td>${esc(n(row.total_tokens_30d))}</td>
        <td>${esc(fmtMoney(row.estimated_cost_today))}</td>
        <td>${esc(fmtMoney(row.estimated_cost_30d))}</td>
      </tr>
    `).join("")
  : `<tr><td colspan="7" class="empty-cell">Sin uso IA registrado.</td></tr>`;

const agentTableRows = agentRows.length
  ? agentRows.map(row => `
      <tr>
        <td><strong>${esc(row.agent_name)}</strong><div class="muted">${esc(row.model_name || "-")}</div></td>
        <td>${esc(n(row.runs_30d))}</td>
        <td>${esc(n(row.errors_30d))}</td>
        <td>${esc(n(row.requires_human_runs))}</td>
        <td>${esc(n(row.high_risk_runs))}</td>
        <td>${esc(String(num(row.avg_confidence).toFixed(2)))}</td>
        <td>${esc(fmtDate(row.last_run_at))}</td>
      </tr>
    `).join("")
  : `<tr><td colspan="7" class="empty-cell">Sin ejecuciones de agentes.</td></tr>`;

const riskTableRows = riskRows.length
  ? riskRows.map(row => {
      const url = caseUrl(row.case_view_token);
      const link = row.case_view_token
        ? `<a class="case-link" href="${url}">#${esc(row.conversation_case_id || row.id)}</a>`
        : `<span class="muted">#${esc(row.conversation_case_id || row.id || "-")}</span>`;
      return `
        <tr>
          <td>${esc(fmtDate(row.created_at))}</td>
          <td>${link}</td>
          <td><strong>${esc(row.agent_name || "-")}</strong><div class="muted">${esc(row.model_name || "-")}</div></td>
          <td>${esc(row.risk_level || row.status || "-")}</td>
          <td>${esc(String(num(row.confidence).toFixed(2)))}</td>
          <td>${num(row.requires_human) === 1 ? "Si" : "No"}</td>
          <td class="msg">${esc(row.error || row.output_preview || "-")}</td>
        </tr>
      `;
    }).join("")
  : `<tr><td colspan="7" class="empty-cell">Sin riesgos recientes.</td></tr>`;

const outboundTableRows = outboundRows.length
  ? outboundRows.map(row => {
      const url = caseUrl(row.case_view_token);
      const link = row.case_view_token
        ? `<a class="case-link" href="${url}">#${esc(row.conversation_case_id || row.id)}</a>`
        : `<span class="muted">#${esc(row.conversation_case_id || row.id || "-")}</span>`;
      return `
        <tr>
          <td>${esc(fmtDate(row.sent_at))}</td>
          <td>${link}</td>
          <td><strong>${esc(row.contact_name || "Cliente")}</strong><div class="muted">${esc(row.wa_id || "-")}</div></td>
          <td>${esc(row.department || "-")}</td>
          <td>${esc(row.final_action || row.intent || "-")}</td>
          <td class="msg">${esc(row.message_preview || "-")}</td>
        </tr>
      `;
    }).join("")
  : `<tr><td colspan="6" class="empty-cell">Sin respuestas outbound recientes.</td></tr>`;

const caseCostRows = caseRows.length
  ? caseRows.map(row => {
      const url = caseUrl(row.case_view_token);
      const link = row.case_view_token
        ? `<a class="case-link" href="${url}">#${esc(row.conversation_case_id || "-")}</a>`
        : `<span class="muted">${esc(row.wa_id || "sin caso")}</span>`;
      return `
        <tr>
          <td>${link}</td>
          <td><strong>${esc(row.contact_name || "Cliente")}</strong><div class="muted">${esc(row.wa_id || "-")}</div></td>
          <td>${esc(n(row.ai_requests))}</td>
          <td>${esc(n(row.total_tokens))}</td>
          <td>${esc(fmtDate(row.last_ai_at))}</td>
        </tr>
      `;
    }).join("")
  : `<tr><td colspan="5" class="empty-cell">Sin casos con actividad IA.</td></tr>`;

const html = `
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>PesasChile HUB - AI Ops Center</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    :root {
      --bg: #ecf0f1;
      --panel: #ffffff;
      --text: #1d2b35;
      --muted: #66737c;
      --border: #d8dee1;
      --primary: #e62158;
      --primary-dark: #b91845;
      --danger: #b42318;
      --warning: #b54708;
      --ok: #027a48;
      --neutral-bg: #f2f4f7;
      --sidebar: #1d2b35;
      --shadow: 0 8px 24px rgba(29, 43, 53, 0.10);
    }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: Arial, Helvetica, sans-serif; background: var(--bg); color: var(--text); }
    .layout { display: grid; grid-template-columns: 240px 1fr; min-height: 100vh; }
    .sidebar { background: var(--sidebar); color: white; padding: 24px 18px; }
    .brand { font-size: 20px; font-weight: 800; margin-bottom: 6px; }
    .brand-sub { color: #cbd5e1; font-size: 13px; line-height: 1.35; margin-bottom: 28px; }
    .nav a { display: block; color: #e5e7eb; text-decoration: none; padding: 12px 14px; border-radius: 10px; margin-bottom: 8px; font-size: 14px; font-weight: 700; }
    .nav a:hover, .nav a.active { background: var(--primary); color: white; }
    .main { padding: 28px; }
    .topbar { display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; margin-bottom: 24px; }
    h1 { margin: 0; font-size: 28px; letter-spacing: -0.03em; }
    .subtitle { color: var(--muted); font-size: 14px; margin-top: 6px; }
    .actions { display: flex; gap: 10px; flex-wrap: wrap; }
    .btn { border: none; background: var(--primary); color: white; padding: 11px 14px; border-radius: 10px; text-decoration: none; font-weight: 800; font-size: 14px; display: inline-block; }
    .btn:hover { background: var(--primary-dark); }
    .btn.secondary { background: white; color: var(--primary); border: 1px solid var(--border); }
    .notice { background: linear-gradient(135deg, #fff7ed, #ffffff); border: 1px solid #fed7aa; border-radius: 18px; padding: 18px; box-shadow: var(--shadow); margin-bottom: 22px; }
    .notice strong { display: block; margin-bottom: 6px; }
    .grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 16px; margin-bottom: 22px; }
    .metric-card { background: var(--panel); border: 1px solid var(--border); border-radius: 18px; padding: 18px; box-shadow: var(--shadow); }
    .metric-card.primary { border-left: 5px solid var(--primary); }
    .metric-card.danger { border-left: 5px solid var(--danger); }
    .metric-card.warning { border-left: 5px solid var(--warning); }
    .metric-card.ok { border-left: 5px solid var(--ok); }
    .metric-label { font-size: 13px; color: var(--muted); margin-bottom: 8px; font-weight: 700; }
    .metric-value { font-size: 26px; font-weight: 900; letter-spacing: -0.04em; }
    .metric-hint { margin-top: 8px; font-size: 12px; color: var(--muted); line-height: 1.35; }
    .two-col { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-bottom: 22px; }
    .panel { background: var(--panel); border: 1px solid var(--border); border-radius: 18px; box-shadow: var(--shadow); overflow: hidden; }
    .panel-header { padding: 18px; border-bottom: 1px solid var(--border); }
    .panel-title { font-size: 18px; font-weight: 900; }
    .panel-hint { font-size: 13px; color: var(--muted); margin-top: 4px; }
    .panel-body { padding: 18px; }
    .bar-row { margin-bottom: 14px; }
    .bar-head { display: flex; justify-content: space-between; gap: 12px; font-size: 14px; margin-bottom: 6px; }
    .bar-head span { color: var(--muted); font-weight: 800; }
    .bar-track { width: 100%; height: 10px; background: var(--neutral-bg); border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }
    .bar-fill { height: 100%; background: linear-gradient(90deg, var(--primary), var(--primary-dark)); border-radius: 999px; }
    .bar-sub { margin-top: 5px; color: var(--muted); font-size: 12px; line-height: 1.35; }
    .table-wrap { width: 100%; overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; min-width: 720px; }
    th { text-align: left; font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; background: #f9fafb; padding: 12px 14px; border-bottom: 1px solid var(--border); white-space: nowrap; }
    td { padding: 12px 14px; border-bottom: 1px solid var(--border); font-size: 14px; vertical-align: top; }
    .case-link { color: var(--primary-dark); font-weight: 900; text-decoration: none; }
    .case-link:hover { text-decoration: underline; }
    .msg { max-width: 420px; line-height: 1.35; }
    .muted { color: var(--muted); font-size: 12px; line-height: 1.35; }
    .empty, .empty-cell { color: var(--muted); text-align: center; padding: 22px; font-size: 14px; }
    @media (max-width: 1280px) { .grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
    @media (max-width: 1100px) { .layout { grid-template-columns: 1fr; } .sidebar { display: none; } .two-col { grid-template-columns: 1fr; } .topbar { flex-direction: column; } }
    @media (max-width: 640px) { .main { padding: 16px; } .grid { grid-template-columns: 1fr; } }
  </style>
</head>
<body>
  <div class="layout">
    <aside class="sidebar">
      <div class="brand">PesasChile HUB</div>
      <div class="brand-sub">Observabilidad de modelos, agentes, tokens y riesgo operacional.</div>
      <nav class="nav">
        <a href="${hubBaseUrl}">Home</a>
        <a href="${hubBaseUrl}/cases">Casos</a>
        <a href="${hubBaseUrl}/dashboard">Dashboard</a>
        <a class="active" href="${aiOpsUrl}">AI Ops</a>
      </nav>
    </aside>
    <main class="main">
      <section class="topbar">
        <div>
          <h1>AI Ops Center</h1>
          <div class="subtitle">Costo estimado, tokens, salud de agentes y trazabilidad de respuestas IA.</div>
        </div>
        <div class="actions">
          <a class="btn secondary" href="${hubBaseUrl}">Home</a>
          <a class="btn secondary" href="${hubBaseUrl}/dashboard">Dashboard</a>
          <a class="btn" href="${aiOpsUrl}">Actualizar</a>
        </div>
      </section>

      <section class="notice">
        <strong>Pricing provisional</strong>
        <div>El costo estimado usa un mapa local configurable en el nodo Code y toma pricing DeepSeek tipo cache miss como referencia conservadora. Cobertura actual del mapa: ${esc(Math.round(pricedCoverage * 100))}% de los modelos detectados.</div>
      </section>

      <section class="grid">
        ${metricCard("Costo estimado hoy", fmtMoney(estimatedCostToday), "Estimación basada en pricing local del workflow.", "primary")}
        ${metricCard("Requests hoy", n(summary.ai_requests_today || 0), "Llamadas IA vistas en router logs del día.", "ok")}
        ${metricCard("Tokens hoy", n(summary.ai_total_tokens_today || 0), "Suma input + output del día.", "primary")}
        ${metricCard("Input tokens hoy", n(summary.ai_input_tokens_today || 0), "Carga de contexto enviada a IA.")}
        ${metricCard("Output tokens hoy", n(summary.ai_output_tokens_today || 0), "Respuesta generada por IA.")}
        ${metricCard("Low confidence hoy", n(summary.low_confidence_today || 0), "Clasificaciones del router con confianza baja.", "warning")}
      </section>

      <section class="grid">
        ${metricCard("Errores agentes hoy", n(summary.agent_errors_today || 0), "Runs con status no success o error no vacío.", "danger")}
        ${metricCard("Runs riesgosos hoy", n(summary.risky_agent_runs_today || 0), "Requiere humano o riesgo high/critical.", "danger")}
        ${metricCard("Outbound hoy", n(summary.outbound_messages_today || 0), "Mensajes outbound visibles en conversación.", "ok")}
        ${metricCard("Modelos hoy", n(summary.models_used_today || 0), "Modelos distintos detectados hoy.")}
        ${metricCard("Costo estimado 30d", fmtMoney(estimatedCost30d), "Baseline económico de los últimos 30 días.", "warning")}
        ${metricCard("Coverage pricing", `${Math.round(pricedCoverage * 100)}%`, "Porcentaje de modelos con regla de costo cargada.")}
      </section>

      <section class="two-col">
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Tokens por día</div>
            <div class="panel-hint">Últimos 14 días vistos desde router logs.</div>
          </div>
          <div class="panel-body">
            ${barRows(dayRows, "day", "total_tokens", row => `Requests: ${n(row.requests)} · Input: ${n(row.input_tokens)} · Output: ${n(row.output_tokens)}`)}
          </div>
        </div>

        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Actividad IA por caso</div>
            <div class="panel-hint">Top conversaciones por tokens o requests IA en 30 días.</div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Caso</th>
                  <th>Cliente</th>
                  <th>Requests IA</th>
                  <th>Total tokens</th>
                  <th>Última actividad</th>
                </tr>
              </thead>
              <tbody>
                ${caseCostRows}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section class="two-col">
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Costo y uso por modelo</div>
            <div class="panel-hint">Costo estimado calculado desde tokens y PRICE_MAP local.</div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Modelo</th>
                  <th>Requests hoy</th>
                  <th>Requests 30d</th>
                  <th>Tokens hoy</th>
                  <th>Tokens 30d</th>
                  <th>Costo hoy</th>
                  <th>Costo 30d</th>
                </tr>
              </thead>
              <tbody>
                ${modelTableRows}
              </tbody>
            </table>
          </div>
        </div>

        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Salud por agente</div>
            <div class="panel-hint">Runs, errores, handoff y riesgo observados en n8n_agent_runs.</div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Agente</th>
                  <th>Runs 30d</th>
                  <th>Errores</th>
                  <th>Requires human</th>
                  <th>High risk</th>
                  <th>Avg confidence</th>
                  <th>Último run</th>
                </tr>
              </thead>
              <tbody>
                ${agentTableRows}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section class="two-col">
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Runs recientes con riesgo o error</div>
            <div class="panel-hint">Vista operativa para revisar alucinación, error o falta de handoff.</div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Fecha</th>
                  <th>Caso</th>
                  <th>Agente</th>
                  <th>Riesgo</th>
                  <th>Confidence</th>
                  <th>Humano</th>
                  <th>Detalle</th>
                </tr>
              </thead>
              <tbody>
                ${riskTableRows}
              </tbody>
            </table>
          </div>
        </div>

        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">Últimas respuestas outbound</div>
            <div class="panel-hint">Respuestas recientes enviadas al cliente para trazabilidad rápida.</div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Fecha</th>
                  <th>Caso</th>
                  <th>Cliente</th>
                  <th>Área</th>
                  <th>Acción</th>
                  <th>Mensaje</th>
                </tr>
              </thead>
              <tbody>
                ${outboundTableRows}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </main>
  </div>
</body>
</html>`;

return [{ json: { html } }];"""


def build_ai_ops_workflow() -> dict:
    return {
        "name": "HUB - AI Ops Center",
        "description": "Dashboard de observabilidad IA para HUB. Fase 1 usa datos existentes de n8n_wa_router_logs, n8n_agent_runs y n8n_conversation_messages. El costo es estimado con pricing DeepSeek cache miss configurable en el nodo Code.",
        "active": False,
        "settings": {},
        "pinData": {},
        "meta": {"templateCredsSetupCompleted": False},
        "versionId": uid(),
        "nodes": [
            {
                "parameters": {"path": "hub/ai-ops", "responseMode": "responseNode", "options": {}},
                "type": "n8n-nodes-base.webhook",
                "typeVersion": 2.1,
                "position": [0, 0],
                "id": uid(),
                "name": "Webhook",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  COUNT(*) AS ai_requests_today,
  COALESCE(SUM(ai_input_tokens), 0) AS ai_input_tokens_today,
  COALESCE(SUM(ai_output_tokens), 0) AS ai_output_tokens_today,
  COALESCE(SUM(ai_total_tokens), 0) AS ai_total_tokens_today,
  COUNT(DISTINCT COALESCE(ai_model, 'unknown')) AS models_used_today,
  COALESCE(SUM(CASE WHEN ai_low_confidence = 1 THEN 1 ELSE 0 END), 0) AS low_confidence_today,
  (
    SELECT COUNT(*)
    FROM n8n_agent_runs ar
    WHERE ar.created_at >= DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'))
      AND (COALESCE(ar.status, 'success') <> 'success' OR COALESCE(ar.error, '') <> '')
  ) AS agent_errors_today,
  (
    SELECT COUNT(*)
    FROM n8n_agent_runs ar
    WHERE ar.created_at >= DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'))
      AND (
        COALESCE(ar.requires_human, 0) = 1
        OR COALESCE(ar.risk_level, '') IN ('high', 'critical')
      )
  ) AS risky_agent_runs_today,
  (
    SELECT COUNT(*)
    FROM n8n_conversation_messages m
    WHERE m.direction = 'outbound'
      AND m.message_text IS NOT NULL
      AND TRIM(m.message_text) <> ''
      AND DATE(COALESCE(m.sent_at, m.created_at)) = DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'))
  ) AS outbound_messages_today
FROM n8n_wa_router_logs
WHERE created_at >= DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'))
  AND COALESCE(ai_provider, '') <> '';""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [208, 0],
                "id": uid(),
                "name": "AI KPI Summary",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  COALESCE(ai_provider, 'unknown') AS provider,
  COALESCE(ai_model, 'unknown') AS model_name,
  COUNT(*) AS requests_30d,
  COALESCE(SUM(ai_input_tokens), 0) AS input_tokens_30d,
  COALESCE(SUM(ai_output_tokens), 0) AS output_tokens_30d,
  COALESCE(SUM(ai_total_tokens), 0) AS total_tokens_30d,
  COALESCE(SUM(CASE WHEN DATE(created_at) = DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')) THEN 1 ELSE 0 END), 0) AS requests_today,
  COALESCE(SUM(CASE WHEN DATE(created_at) = DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')) THEN ai_input_tokens ELSE 0 END), 0) AS input_tokens_today,
  COALESCE(SUM(CASE WHEN DATE(created_at) = DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')) THEN ai_output_tokens ELSE 0 END), 0) AS output_tokens_today,
  COALESCE(SUM(CASE WHEN DATE(created_at) = DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')) THEN ai_total_tokens ELSE 0 END), 0) AS total_tokens_today,
  MAX(created_at) AS last_used_at
FROM n8n_wa_router_logs
WHERE created_at >= DATE_SUB(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'), INTERVAL 30 DAY)
  AND COALESCE(ai_provider, '') <> ''
GROUP BY COALESCE(ai_provider, 'unknown'), COALESCE(ai_model, 'unknown')
ORDER BY total_tokens_30d DESC, requests_30d DESC;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [416, 0],
                "id": uid(),
                "name": "AI Requests by Model",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  COALESCE(agent_name, 'UNKNOWN_AGENT') AS agent_name,
  COALESCE(MAX(model_name), 'unknown') AS model_name,
  COUNT(*) AS runs_30d,
  COALESCE(SUM(CASE WHEN COALESCE(status, 'success') <> 'success' OR COALESCE(error, '') <> '' THEN 1 ELSE 0 END), 0) AS errors_30d,
  ROUND(AVG(COALESCE(confidence, 0)), 3) AS avg_confidence,
  COALESCE(SUM(CASE WHEN COALESCE(requires_human, 0) = 1 THEN 1 ELSE 0 END), 0) AS requires_human_runs,
  COALESCE(SUM(CASE WHEN COALESCE(risk_level, '') IN ('high', 'critical') THEN 1 ELSE 0 END), 0) AS high_risk_runs,
  MAX(created_at) AS last_run_at
FROM n8n_agent_runs
WHERE created_at >= DATE_SUB(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'), INTERVAL 30 DAY)
GROUP BY COALESCE(agent_name, 'UNKNOWN_AGENT')
ORDER BY runs_30d DESC, errors_30d DESC;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [624, 0],
                "id": uid(),
                "name": "AI Agent Performance",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  DATE(created_at) AS day,
  COUNT(*) AS requests,
  COALESCE(SUM(ai_input_tokens), 0) AS input_tokens,
  COALESCE(SUM(ai_output_tokens), 0) AS output_tokens,
  COALESCE(SUM(ai_total_tokens), 0) AS total_tokens
FROM n8n_wa_router_logs
WHERE created_at >= DATE_SUB(DATE(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00')), INTERVAL 14 DAY)
  AND COALESCE(ai_provider, '') <> ''
GROUP BY DATE(created_at)
ORDER BY day ASC;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [832, 0],
                "id": uid(),
                "name": "AI Tokens by Day",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  COALESCE(m.conversation_case_id, 0) AS conversation_case_id,
  c.case_view_token,
  COALESCE(c.contact_name, m.contact_name, l.contact_name, 'Cliente') AS contact_name,
  COALESCE(c.wa_id, m.wa_id, l.wa_id, 'sin_wa_id') AS wa_id,
  COUNT(*) AS ai_requests,
  COALESCE(SUM(l.ai_input_tokens), 0) AS input_tokens,
  COALESCE(SUM(l.ai_output_tokens), 0) AS output_tokens,
  COALESCE(SUM(l.ai_total_tokens), 0) AS total_tokens,
  MAX(l.created_at) AS last_ai_at
FROM n8n_wa_router_logs l
LEFT JOIN n8n_conversation_messages m
  ON m.provider_message_id = l.provider_message_id
 AND m.direction = 'inbound'
LEFT JOIN n8n_conversation_cases c
  ON c.id = m.conversation_case_id
WHERE l.created_at >= DATE_SUB(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'), INTERVAL 30 DAY)
  AND COALESCE(l.ai_provider, '') <> ''
GROUP BY
  COALESCE(m.conversation_case_id, 0),
  c.case_view_token,
  COALESCE(c.contact_name, m.contact_name, l.contact_name, 'Cliente'),
  COALESCE(c.wa_id, m.wa_id, l.wa_id, 'sin_wa_id')
ORDER BY total_tokens DESC, ai_requests DESC
LIMIT 15;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [1040, 0],
                "id": uid(),
                "name": "AI Cases by Activity",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  ar.id,
  ar.created_at,
  ar.agent_name,
  ar.model_name,
  ar.case_id AS conversation_case_id,
  c.case_view_token,
  ar.intent,
  ar.confidence,
  ar.risk_level,
  ar.requires_human,
  ar.status,
  ar.error,
  LEFT(COALESCE(ar.output_json, ''), 300) AS output_preview
FROM n8n_agent_runs ar
LEFT JOIN n8n_conversation_cases c
  ON c.id = ar.case_id
WHERE ar.created_at >= DATE_SUB(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'), INTERVAL 14 DAY)
  AND (
    COALESCE(ar.status, 'success') <> 'success'
    OR COALESCE(ar.error, '') <> ''
    OR COALESCE(ar.requires_human, 0) = 1
    OR COALESCE(ar.risk_level, '') IN ('high', 'critical')
    OR COALESCE(ar.confidence, 0) < 0.75
  )
ORDER BY ar.created_at DESC
LIMIT 25;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [1248, 0],
                "id": uid(),
                "name": "AI Recent Risks",
            },
            {
                "parameters": {
                    "operation": "executeQuery",
                    "query": """SELECT
  m.id,
  m.conversation_case_id,
  c.case_view_token,
  COALESCE(c.contact_name, m.contact_name, 'Cliente') AS contact_name,
  COALESCE(c.wa_id, m.wa_id, 'sin_wa_id') AS wa_id,
  m.department,
  m.intent,
  m.final_action,
  LEFT(COALESCE(m.message_text, ''), 220) AS message_preview,
  COALESCE(m.sent_at, m.created_at) AS sent_at
FROM n8n_conversation_messages m
LEFT JOIN n8n_conversation_cases c
  ON c.id = m.conversation_case_id
WHERE m.direction = 'outbound'
  AND m.message_text IS NOT NULL
  AND TRIM(m.message_text) <> ''
  AND COALESCE(m.sent_at, m.created_at) >= DATE_SUB(CONVERT_TZ(UTC_TIMESTAMP(), '+00:00', '-04:00'), INTERVAL 7 DAY)
ORDER BY COALESCE(m.sent_at, m.created_at) DESC
LIMIT 20;""",
                    "options": {},
                },
                "type": "n8n-nodes-base.mySql",
                "typeVersion": 2.5,
                "position": [1456, 0],
                "id": uid(),
                "name": "AI Recent Outbound",
            },
            {
                "parameters": {"jsCode": AI_OPS_HTML_CODE},
                "type": "n8n-nodes-base.code",
                "typeVersion": 2,
                "position": [1664, 0],
                "id": uid(),
                "name": "Build AI Ops HTML",
            },
            {
                "parameters": {
                    "respondWith": "text",
                    "responseBody": "={{ $json.html }}",
                    "options": {
                        "responseCode": 200,
                        "responseHeaders": {
                            "entries": [{"name": "Content-Type", "value": "text/html; charset=utf-8"}]
                        },
                    },
                },
                "type": "n8n-nodes-base.respondToWebhook",
                "typeVersion": 1.5,
                "position": [1872, 0],
                "id": uid(),
                "name": "Respond to Webhook",
            },
            {
                "parameters": {
                    "content": "## AI Ops Center\nImport candidate para nuevo dashboard HUB de observabilidad IA.\n",
                    "height": 420,
                    "width": 2140,
                    "color": 4,
                },
                "type": "n8n-nodes-base.stickyNote",
                "typeVersion": 1,
                "position": [-96, -160],
                "id": uid(),
                "name": "Sticky Note",
            },
        ],
        "connections": {
            "Webhook": {"main": [[{"node": "AI KPI Summary", "type": "main", "index": 0}]]},
            "AI KPI Summary": {"main": [[{"node": "AI Requests by Model", "type": "main", "index": 0}]]},
            "AI Requests by Model": {"main": [[{"node": "AI Agent Performance", "type": "main", "index": 0}]]},
            "AI Agent Performance": {"main": [[{"node": "AI Tokens by Day", "type": "main", "index": 0}]]},
            "AI Tokens by Day": {"main": [[{"node": "AI Cases by Activity", "type": "main", "index": 0}]]},
            "AI Cases by Activity": {"main": [[{"node": "AI Recent Risks", "type": "main", "index": 0}]]},
            "AI Recent Risks": {"main": [[{"node": "AI Recent Outbound", "type": "main", "index": 0}]]},
            "AI Recent Outbound": {"main": [[{"node": "Build AI Ops HTML", "type": "main", "index": 0}]]},
            "Build AI Ops HTML": {"main": [[{"node": "Respond to Webhook", "type": "main", "index": 0}]]},
        },
    }


def build_home_clone() -> dict:
    source = json.loads((ROOT / "data" / "workflows" / "hub-dashboard-home_4ABXTEsQ6UTArx49.json").read_text(encoding="utf-8"))
    home = {
        "name": "HUB - Dashboard Home - AI Ops CTA",
        "description": "Workflow importable de reemplazo para HUB home con CTA y link a AI Ops Center. Importar inactivo y activar solo después de desactivar el Home actual.",
        "active": False,
        "settings": {},
        "pinData": {},
        "meta": {"templateCredsSetupCompleted": False},
        "versionId": uid(),
        "nodes": deepcopy(source["nodes"]),
        "connections": deepcopy(source["connections"]),
    }

    for node in home["nodes"]:
        node.pop("credentials", None)
        if node["type"] == "n8n-nodes-base.webhook":
            node.pop("webhookId", None)
        if node["name"] == "Code Build Home HTML":
            code = node["parameters"]["jsCode"]
            code = code.replace(
                '        <a href="${baseUrl}/dashboard">Dashboard</a>',
                '        <a href="${baseUrl}/dashboard">Dashboard</a>\n        <a href="${baseUrl}/ai-ops">AI Ops</a>',
            )
            code = code.replace(
                '          <a class="btn" href="${baseUrl}/cases">Ver casos</a>\n          <a class="btn secondary" href="${baseUrl}">Actualizar</a>',
                '          <a class="btn" href="${baseUrl}/cases">Ver casos</a>\n          <a class="btn secondary" href="${baseUrl}/ai-ops">AI Ops</a>\n          <a class="btn secondary" href="${baseUrl}">Actualizar</a>',
            )
            marker = '      <section class="grid">\n        ${metricCard("Casos abiertos", metrics.open_cases || 0, "Casos activos no cerrados.", "ok")}'
            insert = """      <section class=\"panel\">
        <div class=\"panel-header\">
          <div>
            <div class=\"panel-title\">AI Ops Center</div>
            <div class=\"panel-hint\">Observabilidad IA: tokens, requests, costo estimado, errores y riesgo operacional.</div>
          </div>
          <div class=\"actions\">
            <a class=\"btn\" href=\"${baseUrl}/ai-ops\">Abrir AI Ops</a>
            <a class=\"btn secondary\" href=\"${baseUrl}/dashboard\">Ver dashboard operativo</a>
          </div>
        </div>
      </section>

""" + marker
            node["parameters"]["jsCode"] = code.replace(marker, insert)

    return home


def main() -> None:
    (OUT_DIR / "hub_ai_ops_center.import.json").write_text(
        json.dumps(build_ai_ops_workflow(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (OUT_DIR / "hub_dashboard_home_ai_ops_cta.import.json").write_text(
        json.dumps(build_home_clone(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print("Generated workflow imports in", OUT_DIR)


if __name__ == "__main__":
    main()
