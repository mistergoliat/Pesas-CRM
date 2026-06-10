# n8n-auditor-readonly

Mini proyecto local para consultar la API de n8n de PesasChile en modo solo lectura, guardar snapshots sanitizados y auditar referencias a campos críticos.

## Restricciones aplicadas

- Solo usa `GET` sobre endpoints permitidos.
- No implementa `POST`, `PUT`, `PATCH` ni `DELETE`.
- No activa, desactiva, crea, actualiza ni borra workflows.
- No consulta `credentials`.
- No imprime ni guarda la API key.
- Sanitiza campos sensibles antes de guardar cualquier JSON.
- `.env` real queda excluido por `.gitignore`.

## Estructura

```text
n8n-auditor-readonly/
  README.md
  .env.example
  .gitignore
  requirements.txt
  scripts/
    audit_fields.py
    common.py
    fetch_execution_by_id.py
    fetch_recent_executions.py
    fetch_workflow_by_id.py
    fetch_workflows.py
    run_full_snapshot.py
    sanitize_json.py
    test_connection.py
  data/
    workflows/
    executions/
    sanitized/
  audits/
```

## Requisitos

- Python 3.10+
- Conectividad hacia `https://n8n.pesaschile.cl/api/v1`
- Variables de entorno `N8N_BASE_URL` y `N8N_API_KEY`

## Instalación en Windows PowerShell

```powershell
cd "e:\dev\codex\Auditoría Pesas\n8n-auditor-readonly"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Opción 1, variables de entorno en la sesión:

```powershell
$env:N8N_BASE_URL="https://n8n.pesaschile.cl/api/v1"
$env:N8N_API_KEY="TU_API_KEY"
```

Opción 2, archivo local no versionado:

```powershell
Copy-Item .env.example .env
```

Contenido esperado de `.env`:

```dotenv
N8N_BASE_URL=https://n8n.pesaschile.cl/api/v1
N8N_API_KEY=TU_API_KEY
```

## Validación de conexión

```powershell
python scripts/test_connection.py
```

Salida esperada si la API responde:

```text
status: OK
workflows_detected: 42
sample_workflows:
  - id=123 name=WF A active=True
  - id=124 name=WF B active=False
```

Si faltan variables o hay error HTTP/red:

```text
status: error
message: Missing required environment variable: N8N_BASE_URL. Set it in the environment or create a local .env from .env.example.
```

## Snapshot completo

```powershell
python scripts/run_full_snapshot.py
```

Este script ejecuta, en orden:

1. `fetch_workflows.py`
2. `fetch_recent_executions.py --limit 20`
3. `audit_fields.py`

Salida esperada si todo funciona:

```text
id=123 name=WF A active=True node_count=12
id=124 name=WF B active=False node_count=7
Saved 20 executions to data/executions/recent.json
run_full_snapshot summary
workflows_downloaded: 42
executions_downloaded: 20
report_path: ...\audits\field_usage_report.md
errors_found: none
```

## Scripts disponibles

### `fetch_workflows.py`

```powershell
python scripts/fetch_workflows.py
```

- Consulta `GET /workflows`
- Guarda índice sanitizado en `data/workflows/index.json`
- Consulta `GET /workflows/{id}` para cada workflow detectado
- Guarda cada workflow sanitizado como `data/workflows/{workflow_name_slug}_{id}.json`
- Imprime resumen `id`, `name`, `active`, `node_count`

### `fetch_workflow_by_id.py`

```powershell
python scripts/fetch_workflow_by_id.py 123
```

- Consulta `GET /workflows/{id}`
- Guarda el workflow sanitizado en `data/workflows/`

### `fetch_recent_executions.py`

```powershell
python scripts/fetch_recent_executions.py --limit 20
python scripts/fetch_recent_executions.py --workflow-id 123 --status success --limit 50
```

- Consulta `GET /executions`
- Acepta `--workflow-id`, `--status`, `--limit`
- Valida `limit` entre `1` y `200`
- Guarda la respuesta sanitizada en `data/executions/recent.json`

### `fetch_execution_by_id.py`

```powershell
python scripts/fetch_execution_by_id.py 456
```

- Consulta `GET /executions/{id}`
- Guarda la ejecución sanitizada en `data/executions/execution_456.json`

### `sanitize_json.py`

```powershell
python scripts/sanitize_json.py .\data\executions\recent.json
python scripts/sanitize_json.py .\input.json .\data\sanitized\input_sanitized.json
```

- Redacta campos sensibles como `[REDACTED]`
- Si no se indica salida, guarda en `data/sanitized/`

### `audit_fields.py`

```powershell
python scripts/audit_fields.py
```

Busca referencias a estos campos críticos:

- `wa_id`
- `phone_number_id`
- `conversation_case_id`
- `service_code`
- `source_table`
- `source_id`
- `id_order`
- `id_customer`
- `invoice_number`
- `recipient_phone`
- `allowed_to_send`
- `blocked`

Genera `audits/field_usage_report.md` indicando workflow, nodo y path JSON donde aparece cada coincidencia.

## Campos sensibles redactados

- `authorization`
- `cookie`
- `password`
- `secret`
- `token`
- `access_token`
- `refresh_token`
- `api_key`
- `apikey`
- `credential`
- `credentials`
- `x-n8n-api-key`

Además, el sanitizador redacta estructuras tipo `name/value` cuando el `name` corresponde a un campo sensible, útil para headers o parámetros definidos dentro de nodos.

## Archivos que genera

- `data/workflows/index.json`
- `data/workflows/{workflow_name_slug}_{id}.json`
- `data/executions/recent.json`
- `data/executions/execution_{id}.json`
- `data/sanitized/*_sanitized.json`
- `audits/field_usage_report.md`

## Notas

- Todos los scripts leen `N8N_BASE_URL` y `N8N_API_KEY` desde entorno o `.env`.
- Si faltan variables, fallan con mensaje claro y sin tracebacks con secretos.
- No se guarda ninguna copia sin sanitizar.
