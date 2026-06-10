# Field Usage Report

Generated: 2026-06-09 05:49:30 UTC

| Field | Matches | Workflows | Nodes |
| --- | ---: | ---: | ---: |
| `wa_id` | 180 | 31 | 180 |
| `phone_number_id` | 81 | 19 | 81 |
| `conversation_case_id` | 47 | 11 | 47 |
| `service_code` | 155 | 30 | 155 |
| `source_table` | 115 | 27 | 115 |
| `source_id` | 137 | 27 | 137 |
| `id_order` | 153 | 24 | 153 |
| `id_customer` | 118 | 25 | 118 |
| `invoice_number` | 114 | 23 | 114 |
| `recipient_phone` | 12 | 3 | 12 |
| `allowed_to_send` | 11 | 3 | 11 |
| `blocked` | 51 | 14 | 51 |

## `wa_id`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[7].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | MySQL - Get Recent Conversation For Policy | n8n-nodes-base.mySql | `$.parameters.query` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build ResponsePolicy Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[9].parameters.jsonBody` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Send WhatsApp Reopen Template | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[12].parameters.jsonBody`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Send WhatsApp Reply | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Build Cases HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[14].parameters.query`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | Code - Extract Meta Media ID | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | Code - Prepare Store Media | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Store Media BLOB | n8n-nodes-base.mySql | `$.parameters.query` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Get Stored Media | n8n-nodes-base.mySql | `$.parameters.query` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Get Authorized Media Message | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[53].parameters.jsCode`<br>`$.activeVersion.nodes[57].parameters.jsonBody`<br>`$.activeVersion.nodes[58].parameters.query`<br>`$.activeVersion.nodes[64].parameters.subject`<br>`$.activeVersion.nodes[66].parameters.jsonBody`<br>`$.activeVersion.nodes[76].parameters.html`<br>`$.activeVersion.nodes[94].parameters.jsCode`<br>`$.activeVersion.nodes[95].parameters.query`<br>`$.activeVersion.nodes[97].parameters.query`<br>`$.activeVersion.nodes[98].parameters.html`<br>`$.activeVersion.nodes[99].parameters.subject` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Autoreply (definir) | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | UPDATE Cliente / Lead | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Avisar a SAC | n8n-nodes-base.gmail | `$.parameters.subject` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Autoreply rechazo | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code in JavaScript | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML2 | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Send a message | n8n-nodes-base.gmail | `$.parameters.subject` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[36].parameters.jsCode`<br>`$.activeVersion.nodes[40].parameters.jsonBody`<br>`$.activeVersion.nodes[41].parameters.query`<br>`$.activeVersion.nodes[47].parameters.subject`<br>`$.activeVersion.nodes[48].parameters.jsonBody`<br>`$.activeVersion.nodes[82].parameters.html`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Autoreply (definir) | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | UPDATE Cliente / Lead | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Avisar a SAC | n8n-nodes-base.gmail | `$.parameters.subject` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Autoreply rechazo | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[21].parameters.query`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[29].parameters.html`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Ensure Existing Case Token | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Invalid Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Decide Internal Notification | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email1 | n8n-nodes-base.html | `$.parameters.html` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | MySQL - Check Recent Exact Duplicate | n8n-nodes-base.mySql | `$.parameters.query` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Blocked Recent Exact Duplicate | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Validate Auto Reply Rules | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Build Executor Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Input Cotización | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Orden/Peso | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Formatear Respuesta | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Normalize Tool Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Normalize Campaign Context Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Normalize Conversation History Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Normalize Customer Context Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Get Customer Context | n8n-nodes-base.mySql | `$.parameters.query` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[18].parameters.jsCode`<br>`$.activeVersion.nodes[19].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Build Context Resolver Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Status Queries | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Status | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Unknown Event Log | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Normalize Resolver Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Current Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Suppression | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Agent Runs | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_customer_context | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.description`<br>`$.parameters.workflowInputs.schema[0].displayName`<br>`$.parameters.workflowInputs.schema[0].id`<br>`$.parameters.workflowInputs.value.wa_id` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_campaign_context | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.description`<br>`$.parameters.workflowInputs.schema[2].displayName`<br>`$.parameters.workflowInputs.schema[2].id`<br>`$.parameters.workflowInputs.value.wa_id` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_conversation_history | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.description`<br>`$.parameters.workflowInputs.schema[0].displayName`<br>`$.parameters.workflowInputs.schema[0].id`<br>`$.parameters.workflowInputs.value.wa_id` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Debug Final Action | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Send WhatsApp Auto Reply | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Suppression | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Send WhatsApp Auto Reply Suppre | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Rule Decision / Need AI | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Case Scope | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Execute - Get Conversation History AI | n8n-nodes-base.executeWorkflow | `$.parameters.workflowInputs.schema[0].displayName`<br>`$.parameters.workflowInputs.schema[0].id`<br>`$.parameters.workflowInputs.value.wa_id` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Tool - Cotizador Envío Invoice | n8n-nodes-base.executeWorkflow | `$.parameters.workflowInputs.schema[3].displayName`<br>`$.parameters.workflowInputs.schema[3].id`<br>`$.parameters.workflowInputs.value.wa_id` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | HTML | n8n-nodes-base.html | `$.parameters.html` |

## `phone_number_id`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[7].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build ResponsePolicy Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | workflow-level | - | `$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | Code - Extract Meta Media ID | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Get Authorized Media Message | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[53].parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[36].parameters.jsCode`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Validate Auto Reply Rules | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Build Executor Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[18].parameters.jsCode`<br>`$.activeVersion.nodes[19].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Parse Meta Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Build Context Resolver Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Status Queries | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Status | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Unknown Event Log | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Normalize Resolver Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Current Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Suppression | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normaliza WH | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Suppression | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |

## `conversation_case_id`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.conditions.conditions[0].leftValue` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | IF Case Found | n8n-nodes-base.if | `$.parameters.conditions.conditions[0].leftValue` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Build Success Response | n8n-nodes-base.code | `$.parameters.jsCode` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[13].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.conditions.conditions[0].leftValue` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | IF Case Found | n8n-nodes-base.if | `$.parameters.conditions.conditions[0].leftValue` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Build Success Response | n8n-nodes-base.code | `$.parameters.jsCode` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Build Cases HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[14].parameters.query`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | Code - Extract Meta Media ID | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | Code - Prepare Store Media | n8n-nodes-base.code | `$.parameters.jsCode` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Store Media BLOB | n8n-nodes-base.mySql | `$.parameters.query` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Get Stored Media | n8n-nodes-base.mySql | `$.parameters.query` |
| CaRAaRybWrpSZQ7l | HUB - Media DB | MySQL - Get Authorized Media Message | n8n-nodes-base.mySql | `$.parameters.query` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Queue Update | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Decide Internal Notification | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Case Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Mark Case Notified | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Mark Case Bot Replied | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPDATE Case Bot Replied | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPDATE Inbound Conversation Case Link | n8n-nodes-base.mySql | `$.parameters.query` |

## `service_code`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | MySQL - Get Recent Conversation For Policy | n8n-nodes-base.mySql | `$.parameters.query` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Build Cases HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| CiaMMW7sG9VXrGB2 | HUB - Dashboard Analytics | workflow-level | - | `$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| CiaMMW7sG9VXrGB2 | HUB - Dashboard Analytics | Cases by Service | n8n-nodes-base.mySql | `$.parameters.query` |
| CiaMMW7sG9VXrGB2 | HUB - Dashboard Analytics | Build Dashboard HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Queue Update | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Invalid Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Send Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| yd4uEBxR7zjNskKo | Tool - Get Routing Rules AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| yd4uEBxR7zjNskKo | Tool - Get Routing Rules AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| yd4uEBxR7zjNskKo | Tool - Get Routing Rules AI | Fallback No Rules | n8n-nodes-base.code | `$.parameters.jsCode` |
| yd4uEBxR7zjNskKo | Tool - Get Routing Rules AI | Format Routing Rules Tool Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| yd4uEBxR7zjNskKo | Tool - Get Routing Rules AI | Normalize Tool Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[18].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Status Queries | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Unknown Event Log | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Status Source | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Switch Service Code | n8n-nodes-base.switch | `$.parameters.rules.values[0].conditions.conditions[0].leftValue`<br>`$.parameters.rules.values[1].conditions.conditions[0].leftValue` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_routing_rules | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.workflowInputs.schema[1].displayName`<br>`$.parameters.workflowInputs.schema[1].id`<br>`$.parameters.workflowInputs.value.service_code` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Execute - Get Routing Rules | n8n-nodes-base.executeWorkflow | `$.parameters.workflowInputs.schema[1].displayName`<br>`$.parameters.workflowInputs.schema[1].id`<br>`$.parameters.workflowInputs.value.service_code` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Debug Final Action | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Module Dispatcher SAC | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Rule Decision / Need AI | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Case Scope | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |

## `source_table`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Close Source Queue If Need | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Source Queue Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[7].parameters.conditions.conditions[0].leftValue`<br>`$.activeVersion.nodes[8].parameters.conditions.conditions[0].leftValue`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | IF - Source Is Armados | n8n-nodes-base.if | `$.parameters.conditions.conditions[0].leftValue` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | IF - Source Is Mantenciones | n8n-nodes-base.if | `$.parameters.conditions.conditions[0].leftValue` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Cpde - No Source Update Needed | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Queue Update | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Invalid Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Agent Runs | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Prepare Customer Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Status Source | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | IF Status Source Found | n8n-nodes-base.if | `$.parameters.conditions.conditions[0].leftValue` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Switch Status Source Table | n8n-nodes-base.switch | `$.parameters.rules.values[0].conditions.conditions[0].leftValue`<br>`$.parameters.rules.values[1].conditions.conditions[0].leftValue` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Debug Final Action | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |

## `source_id`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Close Source Queue If Need | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Source Queue Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[56].parameters.query`<br>`$.activeVersion.nodes[60].parameters.query`<br>`$.activeVersion.nodes[61].parameters.query`<br>`$.activeVersion.nodes[68].parameters.query`<br>`$.activeVersion.nodes[69].parameters.query`<br>`$.activeVersion.nodes[75].parameters.query`<br>`$.activeVersion.nodes[92].parameters.query`<br>`$.activeVersion.nodes[94].parameters.jsCode`<br>`$.activeVersion.nodes[95].parameters.query`<br>`$.activeVersion.nodes[97].parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Contexto cola | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Queue SAC | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | UPDATE Rechazo | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | UPDATE contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT rechazo | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | UPDATE Otro - Mensajes irrelevantes | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code in JavaScript | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[39].parameters.query`<br>`$.activeVersion.nodes[43].parameters.query`<br>`$.activeVersion.nodes[44].parameters.query`<br>`$.activeVersion.nodes[50].parameters.query`<br>`$.activeVersion.nodes[51].parameters.query`<br>`$.activeVersion.nodes[57].parameters.query`<br>`$.activeVersion.nodes[82].parameters.html`<br>`$.activeVersion.nodes[84].parameters.query`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Sanitizar previo HTTP | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Queue SAC | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | UPDATE Rechazo | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | UPDATE contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT rechazo | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | UPDATE Otro - Mensajes irrelevantes | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Cpde - No Source Update Needed | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Queue Update | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Invalid Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize WhatsApp Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[12].parameters.query`<br>`$.activeVersion.nodes[13].parameters.query`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Agent Runs | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Template Reply Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Outbound Operational Template | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Prepare Customer Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Status Source | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPDATE Status Mantenciones | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPDATE Status Armados | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Debug Final Action | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Module Dispatcher SAC | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Rule Decision / Need AI | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Case Scope | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | HTML | n8n-nodes-base.html | `$.parameters.html` |

## `id_order`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Source Queue Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Prestashop Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.connections.Codes WB.main[0][0].node`<br>`$.activeVersion.connections.Payload por id_order`<br>`$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[16].parameters.query`<br>`$.activeVersion.nodes[22].parameters.query`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[24].name`<br>`$.activeVersion.nodes[24].parameters.query`<br>`$.activeVersion.nodes[25].parameters.query`<br>`$.activeVersion.nodes[29].parameters.query`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[30].parameters.query`<br>`$.activeVersion.nodes[34].parameters.query`<br>`$.activeVersion.nodes[35].parameters.jsCode`<br>`$.activeVersion.nodes[38].parameters.jsonBody`<br>`$.activeVersion.nodes[39].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[64].parameters.subject`<br>`$.activeVersion.nodes[68].parameters.query`<br>`$.activeVersion.nodes[76].parameters.html`<br>`$.activeVersion.nodes[77].parameters.query`<br>`$.activeVersion.nodes[8].parameters.query`<br>`$.activeVersion.nodes[92].parameters.query`<br>`$.activeVersion.nodes[94].parameters.jsCode`<br>`$.activeVersion.nodes[95].parameters.query`<br>`$.activeVersion.nodes[97].parameters.query`<br>`$.activeVersion.nodes[98].parameters.html`<br>`$.activeVersion.nodes[99].parameters.subject`<br>`$.activeVersion.nodes[9].parameters.query`<br>`$.connections.Codes WB.main[0][0].node`<br>`$.connections.Payload por id_order` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Normalize + Queue Fields | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Insert Discarded | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Actualiza "enviado" | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | PS orders elegibles (SET DAY 0) | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Insert / Upsert Queue | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Actualiza procesando | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Actualiza pendiente retry | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Contexto cola | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Payload por id_order | n8n-nodes-base.mySql | `$.name`<br>`$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Actualiza "fallido" auth | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Leer fallidos | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Leer procesando colgados | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Rescate pendientes | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Alerta rescate | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Notificación WSP1 | n8n-nodes-base.httpRequest | `$.parameters.jsonBody` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Alerta fallido | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Avisar a SAC | n8n-nodes-base.gmail | `$.parameters.subject` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code in JavaScript | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML2 | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Send a message | n8n-nodes-base.gmail | `$.parameters.subject` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[0].parameters.query`<br>`$.activeVersion.nodes[17].parameters.query`<br>`$.activeVersion.nodes[18].parameters.query`<br>`$.activeVersion.nodes[22].parameters.query`<br>`$.activeVersion.nodes[23].parameters.jsCode`<br>`$.activeVersion.nodes[25].parameters.jsCode`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[47].parameters.subject`<br>`$.activeVersion.nodes[50].parameters.query`<br>`$.activeVersion.nodes[59].parameters.query`<br>`$.activeVersion.nodes[67].parameters.query`<br>`$.activeVersion.nodes[71].parameters.query`<br>`$.activeVersion.nodes[74].parameters.query`<br>`$.activeVersion.nodes[78].parameters.query`<br>`$.activeVersion.nodes[82].parameters.html`<br>`$.activeVersion.nodes[84].parameters.query`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Insert Discarded | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Leer fallidos | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Leer procesando colgados | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Rescate pendientes | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Alerta rescate | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Alerta fallido | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Sanitizar previo HTTP | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Avisar a SAC | n8n-nodes-base.gmail | `$.parameters.subject` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | INSERT queue mantenciones | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT pendientes | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT rango extendido | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT candidatos por ciclo | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[20].parameters.jsCode`<br>`$.activeVersion.nodes[29].parameters.html`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email1 | n8n-nodes-base.html | `$.parameters.html` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | MySQL - Get Orders | n8n-nodes-base.mySql | `$.parameters.query` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | Build Log Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | Prueba teléfono | n8n-nodes-base.mySql | `$.parameters.query` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | pp order_details | n8n-nodes-base.mySql | `$.parameters.query` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Input Cotización | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Resolver Orden y Peso | n8n-nodes-base.mySql | `$.parameters.query` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Orden/Peso | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Formatear Respuesta | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Normalize Tool Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Normalize Customer Context Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Get Customer Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Format Customer Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[14].parameters.query`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[7].parameters.query`<br>`$.activeVersion.nodes[8].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Postventa Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Armados Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Armado Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Prepare Customer Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Inbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_customer_context | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.description`<br>`$.parameters.workflowInputs.schema[1].displayName`<br>`$.parameters.workflowInputs.schema[1].id`<br>`$.parameters.workflowInputs.value.id_customer`<br>`$.parameters.workflowInputs.value.id_order` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Debug Final Action | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Rule Decision / Need AI | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Department Email | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | HTML | n8n-nodes-base.html | `$.parameters.html` |

## `id_customer`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Prepare n8n_agent_runs Insert | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Source Queue Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Prestashop Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[24].parameters.query`<br>`$.activeVersion.nodes[77].parameters.query`<br>`$.activeVersion.nodes[97].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | PS orders elegibles (SET DAY 0) | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Payload por id_order | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[0].parameters.query`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[50].parameters.query`<br>`$.activeVersion.nodes[59].parameters.query`<br>`$.activeVersion.nodes[67].parameters.query`<br>`$.activeVersion.nodes[71].parameters.query`<br>`$.activeVersion.nodes[74].parameters.query`<br>`$.activeVersion.nodes[78].parameters.query`<br>`$.activeVersion.nodes[84].parameters.query`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Insert Discarded | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Sanitizar previo HTTP | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | INSERT queue mantenciones | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT pendientes | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT rango extendido | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT candidatos por ciclo | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | MySQL - Get Orders | n8n-nodes-base.mySql | `$.parameters.query` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | Build Log Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | Prueba teléfono | n8n-nodes-base.mySql | `$.parameters.query` |
| ONXj6vEHk3zZzCQU | Postventa WhatsApp - Simulacion Base | pp order_details | n8n-nodes-base.mySql | `$.parameters.query` |
| yYnLX20SteSENKzh | Pruebas aisladas | Monetary | n8n-nodes-base.mySql | `$.parameters.query` |
| yYnLX20SteSENKzh | Pruebas aisladas | Percentil | n8n-nodes-base.mySql | `$.parameters.query` |
| yYnLX20SteSENKzh | Pruebas aisladas | Recency | n8n-nodes-base.mySql | `$.parameters.query` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Input Cotización | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Resolver Orden y Peso | n8n-nodes-base.mySql | `$.parameters.query` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Orden/Peso | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Formatear Respuesta | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Normalize Tool Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Normalize Customer Context Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Get Customer Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Format Customer Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[14].parameters.query`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[8].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Armado Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | get_customer_context | @n8n/n8n-nodes-langchain.toolWorkflow | `$.parameters.description`<br>`$.parameters.workflowInputs.schema[2].displayName`<br>`$.parameters.workflowInputs.schema[2].id`<br>`$.parameters.workflowInputs.value.id_customer` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |

## `invoice_number`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Normalize Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| eBpLMvSbYoCpw4kR | AI Orchestrator - Router Master2️⃣ | Code - Return Orchestrator Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cy1azp9oKxl353S1 | HUB - Case Close | workflow-level | - | `$.activeVersion.nodes[1].parameters.query` |
| cy1azp9oKxl353S1 | HUB - Case Close | MySQL - Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.query`<br>`$.activeVersion.nodes[9].parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Get Messages by Contact | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Build Case Detail HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Source Queue Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | MySQL - Get Prestashop Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| pn22AErg8lyoVHCg | HUB - Case Detail | Code - Prepare Hub Detail Lookup | n8n-nodes-base.code | `$.parameters.jsCode` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| Tq396KKbjyvzmXDe | HUB - Case Reopen | Insert Outbound Template Message | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | workflow-level | - | `$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Get Case by Token | n8n-nodes-base.mySql | `$.parameters.query` |
| CXukww4W0CdAgW1Z | HUB - Case Reply | Insert Outbound Message | n8n-nodes-base.mySql | `$.parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | workflow-level | - | `$.activeVersion.nodes[2].parameters.query` |
| MJn4Ug4RQZrFwH6n | HUB - Cases List | Get Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 4ABXTEsQ6UTArx49 | HUB - Dashboard Home | Code Build Home HTML | n8n-nodes-base.code | `$.parameters.jsCode` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | workflow-level | - | `$.activeVersion.nodes[102].parameters.jsCode`<br>`$.activeVersion.nodes[76].parameters.html`<br>`$.activeVersion.nodes[77].parameters.query`<br>`$.activeVersion.nodes[97].parameters.query`<br>`$.activeVersion.nodes[98].parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Execute a SQL query1 | n8n-nodes-base.mySql | `$.parameters.query` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | HTML2 | n8n-nodes-base.html | `$.parameters.html` |
| PAHAimr6n8Xc1StW | Módulo Armados - Productivo✅ | Code - Prepare Insert Outbound Template Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | workflow-level | - | `$.activeVersion.nodes[0].parameters.query`<br>`$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[50].parameters.query`<br>`$.activeVersion.nodes[59].parameters.query`<br>`$.activeVersion.nodes[67].parameters.query`<br>`$.activeVersion.nodes[71].parameters.query`<br>`$.activeVersion.nodes[74].parameters.query`<br>`$.activeVersion.nodes[78].parameters.query`<br>`$.activeVersion.nodes[82].parameters.html`<br>`$.activeVersion.nodes[84].parameters.query`<br>`$.activeVersion.nodes[86].parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Insert Discarded | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Sanitizar previo HTTP | n8n-nodes-base.code | `$.parameters.jsCode` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT datos cliente | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | INSERT queue mantenciones | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT pendientes | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT rango extendido | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT candidatos por ciclo | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | HTML | n8n-nodes-base.html | `$.parameters.html` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | SELECT contacto1 | n8n-nodes-base.mySql | `$.parameters.query` |
| 0xxf51fdhE6SO9IF | Módulo Mantenciones - Beta✅ | Code - Prepare Insert Outbound Template Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code - Prepare Case Close | n8n-nodes-base.code | `$.parameters.jsCode` |
| lLBqxa5xEuWmS3OP | OPS_Case_Closer | Code -  Return Close Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[11].parameters.query`<br>`$.activeVersion.nodes[15].parameters.jsCode`<br>`$.activeVersion.nodes[16].parameters.jsCode`<br>`$.activeVersion.nodes[17].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[29].parameters.html`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.html`<br>`$.activeVersion.nodes[6].parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Normalize Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Build SAC Email Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email | n8n-nodes-base.html | `$.parameters.html` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Existing Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | MySQL - Get Final Case | n8n-nodes-base.mySql | `$.parameters.query` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Update Existing Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Prepare Create Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Return Handoff Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | HTML - Build SAC Email1 | n8n-nodes-base.html | `$.parameters.html` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | workflow-level | - | `$.activeVersion.nodes[0].parameters.jsonExample`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.query`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | When Executed by Another Workflow | n8n-nodes-base.executeWorkflowTrigger | `$.parameters.jsonExample` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Input Cotización | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Resolver Orden y Peso | n8n-nodes-base.mySql | `$.parameters.query` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Validar Orden/Peso | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Formatear Respuesta | n8n-nodes-base.code | `$.parameters.jsCode` |
| 55gKLJHaE7NycwSv | Tool - Cotizar Envío Invoice | Normalize Tool Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Get Campaign Context | n8n-nodes-base.mySql | `$.parameters.query` |
| RiwiIEvg28NLtA2d | Tool - Get Campaign Context AI | Format Campaign Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.query` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Format Conversation History Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| P08KixKROEBYdFvO | Tool - Get Conversation History AI | Get Conversation History | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | workflow-level | - | `$.activeVersion.nodes[2].parameters.query`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Get Customer Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cj0DQo87O6ln1Zcd | Tool - Get Customer Context AI | Format Customer Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[27].parameters.jsCode`<br>`$.activeVersion.nodes[31].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Inbound Conversation Message | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Prepare Insert Canonical Inbound | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | workflow-level | - | `$.activeVersion.nodes[10].parameters.jsCode`<br>`$.activeVersion.nodes[14].parameters.query`<br>`$.activeVersion.nodes[15].parameters.query`<br>`$.activeVersion.nodes[4].parameters.query`<br>`$.activeVersion.nodes[5].parameters.query`<br>`$.activeVersion.nodes[6].parameters.query`<br>`$.activeVersion.nodes[8].parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Active Case | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Messages | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Recent Cases | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Context | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | Code - Build Context Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Armado Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| 88VVN9RcTdKxPOBc | WA_01_Context_Resolver | MySQL - Get Mantenciones Customer Detail | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Context | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Inbound Record | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Message By Recent WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Validate Agent Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Normalize Resolved Context | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Build Agent Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Insert Router Log | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Inbound | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | INSERT Conversation Outbound Auto Reply | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Rule Decision / Need AI | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | UPSERT Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Get Current Conversation Case | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Armados | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Prepare Legacy Payload Mantenciones | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Merge Shipping Quote Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | Tool - Cotizador Envío Invoice | n8n-nodes-base.executeWorkflow | `$.parameters.workflowInputs.schema[0].displayName`<br>`$.parameters.workflowInputs.schema[0].id`<br>`$.parameters.workflowInputs.value.invoice_number` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | SQL Resolve Active Case By WaId | n8n-nodes-base.mySql | `$.parameters.query` |
| cdJ0V9TVbsfKqYag | WhatsApp Webhook Maestro - Meta Router | HTML | n8n-nodes-base.html | `$.parameters.html` |

## `recipient_phone`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[7].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build ResponsePolicy Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.nodes[10].parameters.query`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[8].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Build Meta WhatsApp Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Insert Outbound Message Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Prepare Update Case Query | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Send Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Blocked Send | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | MySQL - Check Recent Exact Duplicate | n8n-nodes-base.mySql | `$.parameters.query` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Blocked Recent Exact Duplicate | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Build Executor Result | n8n-nodes-base.code | `$.parameters.jsCode` |

## `allowed_to_send`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[5].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[7].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Normalize ResponsePolicy Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Validate ResponsePolicy Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Build ResponsePolicy Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Validate Auto Reply Rules | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Build Executor Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[35].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize Action For Switch | n8n-nodes-base.code | `$.parameters.jsCode` |

## `blocked`

| Workflow ID | Workflow Name | Node | Type | Paths |
| --- | --- | --- | --- | --- |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| OuKAinpAEG7FSjjd | AI_AGENT_Analytics | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| vlTv4HHIlLFjI4d7 | AI_AGENT_Audit | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| 4R7gdimU16PP7Lua | AI_AGENT_Campaign | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| zwXTQJMloS86Ile2 | AI_AGENT_Knowledge | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| 06HJ9oKbjVUH9Mch | AI_AGENT_Mailing | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| LzIMwJOonu1MUxqP | AI_AGENT_Postventa | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| KGPxsmRsEPhidzWJ | AI_AGENT_Quote | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode` |
| Ve1vMs3N8VCt7mf9 | AI_AGENT_ResponsePolicy | Code - Normalize ResponsePolicy Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| iWkmLsRP9rO5GXEa | AI_AGENT_SAC | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | workflow-level | - | `$.activeVersion.nodes[3].parameters.jsCode`<br>`$.activeVersion.nodes[4].parameters.jsCode`<br>`$.activeVersion.nodes[6].parameters.jsCode`<br>`$.activeVersion.nodes[9].parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Validate Output | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Build DeepSeek Payload | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Parse DeepSeek JSON | n8n-nodes-base.code | `$.parameters.jsCode` |
| aShY1Hw9bQUgk9ld | AI_AGENT_Sales | Code - Return Agent Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | workflow-level | - | `$.activeVersion.nodes[20].parameters.jsCode` |
| YWNXWEKjtstgckbq | OPS_Handoff_Manager | Code - Mock Handoff Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | workflow-level | - | `$.activeVersion.connections.IF - Recent Exact Duplicate Exists.main[0][0].node`<br>`$.activeVersion.connections.IF - Send Prepared.main[1][0].node`<br>`$.activeVersion.nodes[12].name`<br>`$.activeVersion.nodes[12].parameters.jsCode`<br>`$.activeVersion.nodes[9].name`<br>`$.activeVersion.nodes[9].parameters.jsCode`<br>`$.connections.IF - Recent Exact Duplicate Exists.main[0][0].node`<br>`$.connections.IF - Send Prepared.main[1][0].node` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Blocked Send | n8n-nodes-base.code | `$.name`<br>`$.parameters.jsCode` |
| OjXdQLuEASUySYJZ | OPS_Response_Executor_SendWhatsApp | Code - Return Blocked Recent Exact Duplicate | n8n-nodes-base.code | `$.name`<br>`$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | workflow-level | - | `$.activeVersion.nodes[1].parameters.jsCode`<br>`$.activeVersion.nodes[2].parameters.jsCode`<br>`$.activeVersion.nodes[3].parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Normalize Executor Input | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Validate Auto Reply Rules | n8n-nodes-base.code | `$.parameters.jsCode` |
| thYGshaPfWhB7ywN | OPS_Response_Executor | Code - Build Executor Result | n8n-nodes-base.code | `$.parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | workflow-level | - | `$.activeVersion.nodes[35].parameters.jsCode` |
| kyLgH5OVlPRFEQql | WA_00_Webhook_Master | Code - Normalize Action For Switch | n8n-nodes-base.code | `$.parameters.jsCode` |
