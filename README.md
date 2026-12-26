# TicketPilot - Support Ticket Triage Agent

## Project Overview

**TicketPilot** is an AI-powered customer support ticket triage agent designed to automate and assist with the initial handling of customer support requests.

The project uses a Large Language Model (LLM), Python tools, retrieval-augmented generation (RAG), and API development to build an intelligent support assistant capable of retrieving relevant information, classifying tickets, checking order details, assessing refund eligibility, and drafting policy-grounded responses. The initial LLM integration and tool-calling workflow have been implemented using Groq.

The objective is to develop a practical AI agent that can interact with external tools, retrieve relevant knowledge, make informed decisions, and escalate uncertain cases when human intervention is required.

This project is being developed as part of a four-week remote AI Engineer internship at SkillMe.

## Project Objectives

- Understand and implement LLM function and tool calling.
- Build Python functions that an LLM can select and execute.
- Develop a multi-tool customer support triage agent.
- Implement retrieval-augmented generation (RAG) for policy-grounded responses.
- Integrate the AI agent into an API using FastAPI or Flask.
- Evaluate agent performance using a test dataset and relevant metrics.
- Implement safety guardrails and human escalation for uncertain cases.
- Develop a structured, maintainable and documented Python project.

## Dataset and Knowledge Base

The project will use simulated customer support tickets and supporting information.

Planned data and knowledge resources include:

- Customer support ticket records.
- Simulated order information and order statuses.
- Refund eligibility information.
- Customer support and refund policy documents.
- Evaluation examples for testing agent behaviour.

The project data and knowledge base will be developed progressively throughout the four-week implementation.

## Technology Stack

- Python
- Groq API and Large Language Models (LLMs)
- LLM Function / Tool Calling
- Pandas
- JSON
- Python-dotenv
- Embeddings and Semantic Search
- Retrieval-Augmented Generation (RAG)
- Scikit-learn (evaluation utilities where appropriate)
- FastAPI or Flask
- Git and GitHub

## Project Structure

```text
ticketpilot_support_ticket_triage_agent/
├── data/
│   └── orders.py
├── src/
│   ├── __init__.py
│   ├── order_tools.py
│   ├── test_groq.py
│   ├── test_tool_calling.py
│   └── tool_schemas.py
├── tests/
│   └── test_order_tools.py
├── .env.example
├── README.md
└── requirements.txt
```

## Four-Week Project Roadmap

### Week 1 – First Tool-Calling LLM (Completed)

**Objectives:**

- Understand the fundamentals of LLM tool calling.
- Connect a Python application to an LLM provider.
- Define a Python function for retrieving order status.
- Describe the function using a tool schema.
- Allow the LLM to decide when to call the function.
- Execute the requested Python function and return its result to the LLM.
- Understand the complete tool-calling interaction cycle.

**Planned Implementation:**

- Groq API integration using the `groq` Python client and environment-based API key loading with `python-dotenv`.
- `get_order_status()` Python function in `src/order_tools.py`, retrieving simulated order details from `data/orders.py` and returning an error for an unknown order ID.
- `order_tool` function schema in `src/tool_schemas.py`, defining the tool name, description, and required `order_id` parameter.
- Tool-call detection and execution in `src/test_tool_calling.py`, including extraction of the function name and JSON arguments.
- Tool results returned to the LLM with the corresponding tool-call ID.
- Final natural-language customer response generated from the retrieved order information.
- Basic API connectivity test in `src/test_groq.py` and order lookup tests in `tests/test_order_tools.py`.

### Week 2 – Multi-Tool Triage Agent

**Objectives:**

- Expand the initial tool-calling application.
- Develop a multi-tool customer support agent.
- Implement a controlled tool-calling loop.
- Combine multiple support operations in one workflow.

**Planned Implementation:**

- Simulated customer support ticket data.
- Order status lookup tool.
- Ticket classification tool.
- Refund eligibility checking tool.
- Multi-round tool execution.
- Maximum-round safety limit.

### Week 3 – RAG for Policy-Grounded Replies

**Objectives:**

- Build a knowledge retrieval system for customer support policies.
- Understand embeddings and semantic similarity.
- Ground generated responses in retrieved policy information.
- Reduce unsupported or fabricated responses.

**Planned Implementation:**

- Customer support policy knowledge base.
- Text embeddings.
- Embedding caching.
- Cosine similarity search.
- Relevant policy retrieval.
- Policy-grounded response generation.
- Source references in generated replies.

### Week 4 – API, Evaluation and Guardrails

**Objectives:**

- Expose the AI agent through an API.
- Evaluate the agent's performance.
- Implement safeguards for uncertain or unsupported decisions.
- Prepare the final project documentation and demonstration.

**Planned Implementation:**

- FastAPI or Flask endpoint.
- Request validation and error handling.
- Agent evaluation dataset.
- Evaluation metrics and accuracy analysis.
- Safety guardrails.
- Human escalation for uncertain cases.
- Final documentation and project demonstration.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/ticketpilot_support_ticket_triage_agent.git

cd ticketpilot_support_ticket_triage_agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env` and add the API credentials for your selected LLM provider.

Never commit `.env` or expose API credentials publicly.

## Current Project Status

**Current Status:** Project Initialised | Week 1 – First Tool-Calling LLM (Completed)

The initial Groq integration and complete tool-calling workflow have been implemented and tested. The LLM can request the `get_order_status()` function, the Python application executes it using the simulated order data, and the tool result is returned to the LLM to generate a customer-friendly response. The project will continue through the remaining milestones in the four-week roadmap.

## Author

**Francis Parwez**

AI Engineer Internship | SkillMe

GitHub: https://github.com/francisparwez

LinkedIn: https://www.linkedin.com/in/francisparwez/
