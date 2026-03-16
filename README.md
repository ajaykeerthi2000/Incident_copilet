# Enterprise AI Incident Copilot

An **AI-driven incident investigation engine** that integrates with **ServiceNow** to automatically analyze incidents, retrieve historical cases, reason about possible root causes, and update **ServiceNow work notes** with investigation results.

This project demonstrates how **agentic AI workflows** can assist SRE and ITSM teams by automating the first level of incident investigation.

---

# 🚀 Overview

The **Enterprise AI Incident Copilot** continuously monitors **active incidents in ServiceNow**, runs an AI-driven investigation workflow, and writes a **root cause analysis (RCA)** back to the ticket.

The system uses:

* **LangGraph** → agent workflow orchestration
* **RAG (Retrieval Augmented Generation)** → retrieve similar historical incidents
* **pgvector + PostgreSQL** → store incident embeddings
* **Groq LLM API** → reasoning engine
* **ServiceNow REST APIs** → incident ingestion and updates

The result is an **AI investigation assistant for IT operations teams**.

---

# 🧠 System Architecture

```
ServiceNow Incident
        │
        ▼
Incident Worker (Polling Service)
        │
        ▼
LangGraph Investigation Pipeline
        │
        ├── Retrieve Similar Incidents (RAG)
        │
        ├── Log Analysis Tool
        │
        ├── Metrics Analysis Tool
        │
        ▼
LLM Reasoning Agent (Groq)
        │
        ▼
Root Cause + Confidence Score
        │
        ▼
ServiceNow Work Notes Update
```

---

# ⚙️ Core Components

## 1️⃣ Incident Worker

A background worker that:

* polls ServiceNow for **active incidents**
* triggers the investigation pipeline
* updates ServiceNow work notes

File:

```
app/workers/incident_worker.py
```

---

## 2️⃣ LangGraph Investigation Engine

The AI reasoning pipeline is implemented using **LangGraph**.

Workflow:

```
Fetch Incident
      ↓
Retrieve Similar Incidents
      ↓
LLM Reasoning
      ↓
Confidence Evaluation
      ↓
Tool Loop (if confidence low)
      ↓
Final Root Cause
```

File:

```
app/agents/incident_graph.py
```

---

## 3️⃣ Retrieval System (RAG)

Historical incidents are embedded using **Sentence Transformers** and stored in **PostgreSQL with pgvector**.

The system retrieves the **most similar historical incidents** to guide reasoning.

Tables used:

```
incidents
incident_embeddings
incident_resolutions
```

---

## 4️⃣ Investigation Tools

The AI agent can call structured tools:

| Tool           | Purpose                            |
| -------------- | ---------------------------------- |
| Retrieval Tool | Fetch similar historical incidents |
| Log Tool       | Analyze system logs                |
| Metrics Tool   | Check CPU / memory / error rates   |
| CI Resolver    | Map CI sys_id → CI name            |

Location:

```
app/tools/
```

---

## 5️⃣ ServiceNow Integration

Two connectors are used:

### Fetch Incidents

```
GET /api/now/table/incident
```

### Update Work Notes

```
PATCH /api/now/table/incident/{sys_id}
```

Files:

```
app/connectors/servicenow_connector.py
app/services/servicenow_update_service.py
```

---

# 📊 Example AI Investigation Output

When an incident is processed, the system writes:

```
AI Investigation Summary

Root Cause:
SMTP service timeout

Investigation Summary:
Email sending failure caused by mail queue backlog.

Confidence Score:
0.8
```

directly into the **ServiceNow Work Notes** section.

---

# 🗂 Project Structure

```
Incident_Copilot
│
├── app
│   ├── agents
│   │   └── incident_graph.py
│   │
│   ├── ai
│   │   ├── groq_client.py
│   │   └── embedding_generator.py
│   │
│   ├── connectors
│   │   └── servicenow_connector.py
│   │
│   ├── core
│   │   ├── config.py
│   │   └── logger.py
│   │
│   ├── db
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── services
│   │   ├── ingestion_service.py
│   │   ├── embedding_service.py
│   │   ├── ci_service.py
│   │   └── servicenow_update_service.py
│   │
│   ├── tools
│   │   ├── retrieval_tool.py
│   │   ├── log_tool.py
│   │   └── metrics_tool.py
│   │
│   └── workers
│       └── incident_worker.py
│
├── pipelines
│   └── embedding_pipeline.py
│
├── requirements.txt
└── README.md
```

---

# 🛠 Setup Guide

## 1️⃣ Clone Repository

```
git clone https://github.com/ajaykeerthi2000/Incident_copilet.git

cd incident-copilot
```

---

## 2️⃣ Create Virtual Environment

```
python -m venv venv

source venv/bin/activate   # Linux/Mac

venv\Scripts\activate      # Windows
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file.

```
DATABASE_URL=postgresql://user:password@localhost:5432/incidents

SERVICENOW_INSTANCE=https://your-instance.service-now.com
SERVICENOW_USER=your_user
SERVICENOW_PASSWORD=your_password

GROQ_API_KEY=your_groq_key
```

---

## 5️⃣ Setup PostgreSQL

Install PostgreSQL and enable **pgvector**.

```
CREATE EXTENSION vector;
```

---

## 6️⃣ Load Historical Incident Data

Run the ingestion pipeline:

```
python pipelines/embedding_pipeline.py
```

This will:

1. load incidents
2. generate embeddings
3. store vectors in PostgreSQL

---

# ▶️ Running the System

Start the incident worker:

```
python -m app.workers.incident_worker
```

The worker will:

1. fetch active ServiceNow incidents
2. run the AI investigation pipeline
3. update ServiceNow work notes

---

# 🧪 Testing the System

Create a test incident in ServiceNow:

Example:

```
Short Description:
Users unable to send emails

Description:
Multiple employees report email sending failures.

Configuration Item:
email-server
```

Within a few seconds the worker will process the incident and update the ticket with AI analysis.

---

# 🔍 Observability

The system logs:

* incident processing
* LLM reasoning
* tool execution
* ServiceNow updates

Logs appear in the terminal during execution.

---

# 📈 Future Improvements

Potential enhancements:

* LangSmith observability integration
* Event-driven ServiceNow triggers
* Slack / Teams notifications
* Incident prioritization
* Automated remediation workflows

---

# 📜 License

Ajay Keerthi Licence

---

# 👨‍💻 Author

Built as a **learning project demonstrating enterprise AI incident investigation workflows using LangGraph and RAG**.
