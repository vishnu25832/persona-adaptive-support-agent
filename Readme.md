# Persona-Adaptive Customer Support Agent

## Project Overview

This project is an AI-powered customer support assistant that adapts its response style based on the user's communication persona.

Instead of providing the same response to every user, the system first identifies whether the user is:

* A Technical Expert
* A Frustrated User
* A Business Executive

After identifying the persona, the application retrieves relevant information from a knowledge base using Retrieval-Augmented Generation (RAG) and generates a personalized response using Google's Gemini model.

The system also detects sensitive topics such as billing disputes, refunds, and legal concerns, and automatically escalates those requests to a human support agent.

---

## Problem Statement

Traditional support chatbots often provide generic responses that do not consider the communication style of different users.

For example:

* Developers usually expect technical details and troubleshooting steps.
* Frustrated customers need simple and empathetic guidance.
* Business stakeholders prefer concise answers focused on impact and resolution timelines.

This project addresses that challenge by combining persona classification with RAG-based knowledge retrieval.

---

## Key Features

### Persona Classification

The application classifies incoming messages into one of three personas:

* Technical Expert
* Frustrated User
* Business Executive

### Retrieval-Augmented Generation (RAG)

Relevant support documents are stored in a vector database and retrieved based on semantic similarity.

### Adaptive Response Generation

Responses are generated differently depending on the detected persona.

Examples:

* Technical Expert → Detailed technical explanation
* Frustrated User → Empathetic step-by-step guidance
* Business Executive → Concise business-focused response

### Escalation System

Sensitive requests involving:

* Billing
* Refunds
* Duplicate Charges
* Legal Concerns

are automatically escalated to a human support representative.

### Interactive Web Interface

A Streamlit-based web interface allows users to interact with the support agent in real time.

---

## System Architecture

User Query

↓

Persona Classification

↓

Knowledge Retrieval (RAG)

↓

Adaptive Prompt Construction

↓

Gemini Response Generation

↓

Escalation Check

↓

Final Response

---

## Technologies Used

| Technology    | Purpose                                      |
| ------------- | -------------------------------------------- |
| Python        | Backend Development                          |
| Gemini API    | Persona Classification & Response Generation |
| ChromaDB      | Vector Database                              |
| Streamlit     | Web Interface                                |
| python-dotenv | Environment Management                       |

---

## Project Structure

```text
persona-support-agent/

├── data/
│   ├── api_troubleshooting.md
│   ├── billing_policy.txt
│   └── password_reset_guide.txt
│
├── src/
│   ├── classifier.py
│   ├── rag_pipeline.py
│   ├── generator.py
│   └── escalator.py
│
├── app.py
├── main_agent.py
├── ingest.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd persona-support-agent
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### 5. Ingest Knowledge Base

```bash
python ingest.py
```

### 6. Run Application

```bash
streamlit run app.py
```

---

## Example Queries

### Technical Expert

```text
Our production API returns 401 Unauthorized.
```

### Frustrated User

```text
This password reset is terrible and still not working.
```

### Business Executive

```text
Our operational uptime is decreasing and we need a timeline.
```

### Escalation Scenario

```text
I want a refund for duplicate charges.
```

---

## Future Improvements

* Conversation Memory
* PDF Knowledge Base Support
* Confidence-Based Escalation
* Advanced Analytics Dashboard
* Multi-Language Support

---

## Author

Vishnu Vardhan

Developed as part of the Persona-Adaptive Customer Support Agent assignment.
