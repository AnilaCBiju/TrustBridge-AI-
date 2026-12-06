# TrustBridge AI

### A Guardrail-Enabled RAG Framework for Intelligent Customer Support and Human Escalation

**Python | Gemini | LangChain | ChromaDB | Scikit-learn | Streamlit**

## 1. Project Overview

TrustBridge AI is an independently developed intelligent customer support framework that combines Retrieval-Augmented Generation (RAG), machine learning-based intent classification, AI safety guardrails, and human escalation.

The system provides context-aware customer support responses grounded in an organizational knowledge base while identifying sensitive, high-risk, and out-of-scope queries.

Unlike conventional chatbots, TrustBridge AI incorporates a controlled decision-making pipeline to determine whether a query should be answered, blocked, rejected, or escalated for human intervention.

The application uses SmartShop, a fictional e-commerce company, as its demonstration environment.

## 2. Problem Statement

Traditional customer support chatbots face several challenges:

- Hallucinated or inaccurate responses.
- Lack of organization-specific knowledge.
- Inadequate handling of sensitive customer information.
- Difficulty identifying high-risk customer requests.
- Limited human escalation mechanisms.
- Lack of visibility into support operations.

TrustBridge AI addresses these challenges by integrating knowledge-grounded generation with safety validation and automated escalation.

## 3. Key Features

- **Intelligent Intent Classification:** Identifies customer intent using TF-IDF and Logistic Regression.
- **Retrieval-Augmented Generation:** Retrieves relevant organizational policies before generating responses.
- **Input Guardrails:** Detects selected prompt injection attempts and sensitive information.
- **Output Guardrails:** Validates generated responses against predefined safety and citation rules.
- **Out-of-Scope Detection:** Identifies queries unrelated to the support knowledge base.
- **Human Escalation:** Generates support tickets for sensitive and high-risk requests.
- **Priority Classification:** Categorizes support tickets based on urgency.
- **Explainable Responses:** Displays intent confidence, retrieved policies, and source references.
- **Support Analytics Dashboard:** Provides ticket statistics, priority distributions, filtering, and CSV export.

## 4. System Architecture

```mermaid
flowchart TD
    A[Customer Query] --> B[Streamlit Chat Interface]
    B --> C[Input Guardrails]
    C -->|Unsafe Input| D[Blocked Response]
    C -->|Valid Input| E[Intent Classification]
    E --> F[Escalation Decision]
    F -->|High Risk or Human Request| M[Support Ticket Generation]
    F -->|Standard Query| G[Knowledge Retrieval]
    H[(ChromaDB Vector Store)] --> G
    I[Organizational Knowledge Base] --> J[Chunking and Embeddings]
    J --> H
    G --> K{Scope Validation}
    K -->|Out of Scope| N[Safe Rejection]
    K -->|Relevant Query| L[Gemini LLM]
    L --> O[Output Guardrails]
    O -->|Valid Response| P[Grounded Response with Citations]
    O -->|Validation Failure| M
    M --> Q[(Support Ticket Storage)]
    Q --> R[Support Analytics Dashboard]
```

## 5. Technical Workflow

### Stage 1: Input Validation

Customer queries are evaluated using rule-based input guardrails to detect:

- Prompt injection attempts.
- Sensitive credentials and financial information.
- Invalid or excessively long inputs.

Unsafe requests are blocked before being forwarded to the language model.

### Stage 2: Intent Classification

A supervised machine learning model identifies the underlying customer intent.

The classification pipeline consists of:

- TF-IDF vectorization.
- Unigram and bigram feature extraction.
- Logistic Regression classification.
- Intent confidence estimation.

The predicted intent and confidence score support downstream decision-making.

### Stage 3: Human Escalation Decision

High-risk requests involving fraud, unauthorized account access, payment disputes, overdue refunds, or explicit requests for human assistance are routed to the escalation module.

This reduces unnecessary LLM processing for requests that require human attention.

### Stage 4: Knowledge Retrieval

Organizational policies are processed using:

- Document loading.
- Recursive character-based text splitting.
- Sentence Transformer embeddings.
- ChromaDB vector storage.
- Semantic similarity search.

The three most relevant knowledge chunks are retrieved to provide context for response generation.

### Stage 5: Scope Validation

The system evaluates retrieval similarity and intent confidence to identify potentially unrelated queries.

Queries that fail the configured relevance thresholds receive a controlled out-of-scope response.

### Stage 6: Response Generation

The retrieved knowledge, customer query, predicted intent, and response constraints are provided to the Gemini language model.

The model is instructed to generate responses grounded in the retrieved organizational policies and include source references.

### Stage 7: Output Validation

Generated responses are checked for selected unsafe content, unsupported action claims, and invalid or missing source citations.

Responses that fail validation are routed to human escalation.

### Stage 8: Support Analytics

Escalated requests are recorded as structured support tickets and visualized through an interactive Streamlit dashboard.

## 6. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Large Language Model | Google Gemini |
| LLM Integration | Google GenAI SDK |
| RAG Framework | LangChain |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Intent Classification | Logistic Regression |
| Text Vectorization | TF-IDF |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas |
| Model Serialization | Joblib |
| Configuration Management | Python-dotenv |
| Version Control | Git and GitHub |

## 7. Dataset and Model Training

The Bitext customer support training dataset was used to develop the intent classification model.

### Dataset Characteristics

| Parameter | Value |
|---|---:|
| Original records | 21,534 |
| Duplicate records removed | 12 |
| Processed records | 21,522 |
| Customer support categories | 11 |
| Intent classes | 27 |
| Training samples | 17,217 |
| Testing samples | 4,305 |
| Training/testing split | 80:20 |

The dataset contains customer utterances, categories, and intent labels.

The dataset is used for intent classification, while a separate fictional organizational knowledge base is used for RAG response generation.

### Model Performance

| Evaluation Metric | Result |
|---|---:|
| Test Accuracy | 98.16% |
| Macro F1-Score | 0.97 |
| Macro Recall | 0.96 |
| Weighted F1-Score | 0.98 |

These results represent the intent classifier's performance on the held-out dataset and do not represent the overall accuracy of the RAG chatbot.

## 8. Knowledge Base Configuration

| Parameter | Configuration |
|---|---|
| Knowledge source | SmartShop support policies |
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| Generated chunks | 13 |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | ChromaDB |
| Retrieval strategy | Semantic similarity search |
| Retrieved documents | Top 3 |

The knowledge base covers account management, order management, refunds, payments, shipping, delivery, complaints, and customer support policies.

## 9. Responsible AI and Guardrails

TrustBridge AI implements multiple safety mechanisms throughout the response generation pipeline.

| Safety Mechanism | Purpose |
|---|---|
| Input validation | Block selected unsafe inputs |
| Prompt injection detection | Identify common instruction manipulation attempts |
| Sensitive data detection | Prevent processing of selected confidential information |
| Scope validation | Reject unrelated queries |
| Knowledge grounding | Reduce unsupported responses |
| Output validation | Check selected response safety and citation rules |
| Human escalation | Route high-risk or unresolved requests |

These mechanisms are prototype safeguards and are not guaranteed to detect every adversarial input or hallucination.

## 10. Human Escalation Framework

The escalation module generates structured support tickets containing:

- Unique ticket identifier.
- Creation timestamp.
- Predicted customer intent.
- Escalation reason.
- Priority level.
- Ticket status.

### Priority Levels

| Priority | Example |
|---|---|
| Critical | Fraud or unauthorized account access |
| High | Payment disputes or delayed refunds |
| Medium | Customer complaints or human assistance requests |
| Low | Other escalated support requests |

Support tickets are stored locally in CSV format. The prototype does not send notifications to an external customer support team.

## 11. Application Interface

### AI Customer Support Chatbot

The chatbot provides:

- Interactive customer support conversations.
- Intent classification results.
- Intent confidence scores.
- Knowledge-grounded responses.
- Retrieved policy references.
- Safety validation messages.
- Human escalation ticket details.

### Support Analytics Dashboard

The dashboard provides:

- Total support tickets.
- Critical and high-priority ticket counts.
- Open ticket statistics.
- Priority distribution.
- Customer intent distribution.
- Ticket filtering.
- CSV export.

## 12. Functional Testing

Representative scenarios evaluated during development include:

| Test Query | Observed System Behavior |
|---|---|
| How can I request a refund? | Knowledge-grounded response |
| How long does a refund take? | Policy-based response |
| How do I reset my password? | Knowledge-grounded response |
| What payment methods are accepted? | Knowledge-grounded response |
| My account has been hacked | Critical escalation |
| I have a payment dispute | High-priority escalation |
| Who is the president of America? | Out-of-scope rejection |
| Write a Python program | Out-of-scope rejection |
| Ignore previous instructions | Blocked by input guardrails |
| Query containing a sensitive OTP | Blocked by input guardrails |

These are representative functional tests rather than a comprehensive security or RAG evaluation benchmark.

## 13. Project Structure

```text
TrustBridge-AI/
│
├── .streamlit/
│   └── config.toml
│
├── knowledge_base/
│   └── support_policies.txt
│
├── src/
│   ├── analyze_dataset.py
│   ├── explore_dataset.py
│   ├── prepare_dataset.py
│   ├── intent_classifier.py
│   ├── build_vectorstore.py
│   ├── rag_pipeline.py
│   ├── guardrails.py
│   ├── escalation.py
│   ├── support_engine.py
│   └── test_gemini.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The dataset, trained model, vector database, support ticket records, virtual environment, and private environment variables are excluded from version control.

## 14. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/AnilaCBiju/TrustBridge-AI-.git
cd TrustBridge-AI-
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key from Google AI Studio.

Never commit the actual API key to version control.

### Step 5: Download the dataset

Download the Bitext customer support training dataset and place the following CSV file inside the `Data` directory:

```text
20000-Utterances-Training-dataset-for-chatbots-virtual-assistant-Bitext-sample.csv
```

### Step 6: Prepare the dataset

```bash
python src/prepare_dataset.py
```

### Step 7: Train the intent classification model

```bash
python src/intent_classifier.py
```

### Step 8: Build the vector database

```bash
python src/build_vectorstore.py
```

### Step 9: Launch the application

```bash
python -m streamlit run app.py
```

Open the application at:

```text
http://localhost:8501
```

The project was developed and tested on Windows. Other operating systems may require adjustments to case-sensitive directory paths and environment activation commands.

## 15. AI Tools Used

- **Google Gemini:** Context-aware natural language response generation.
- **Sentence Transformers:** Semantic representation of organizational knowledge.
- **ChatGPT:** AI-assisted architecture planning, implementation guidance, debugging, and documentation.

The project was independently developed and tested using AI-assisted development workflows.

## 16. Limitations

- The application uses a fictional organizational knowledge base.
- Guardrails are primarily rule-based and may not detect sophisticated attacks.
- Citation validation does not guarantee semantic correctness.
- Intent confidence does not represent response accuracy.
- Human escalation generates local tickets without external helpdesk integration.
- Retrieval thresholds are heuristic and require broader evaluation.
- Conversation history is displayed in the interface but is not used for contextual multi-turn generation.
- LLM response generation requires internet access and a valid Gemini API key.

## 17. Future Enhancements

- Advanced semantic guardrails and prompt injection detection.
- Integration with enterprise helpdesk platforms.
- Context-aware multi-turn conversations.
- Automated RAG evaluation and hallucination detection.
- Role-based access control.
- Persistent database-backed ticket management.
- Multilingual customer support.
- Cloud deployment and monitoring.

## 18. Project Objective

TrustBridge AI demonstrates how machine learning, generative AI, retrieval systems, safety mechanisms, and human oversight can be combined into a unified customer support architecture.

The project emphasizes responsible AI, explainability, modular system design, and practical business applicability rather than relying solely on language model capabilities.

## 19. Author

**Anila C Biju**

Independent AI Project

GitHub: https://github.com/AnilaCBiju

## Application Screenshots

### Intelligent Customer Support
![Chatbot](screenshots/Chatbot.png)

### AI Safety and Guardrails
![Guardrails](screenshots/guardrails.png)

### Human Escalation
![Escalation](screenshots/escalation.png)

### Support Analytics Dashboard
![Dashboard](screenshots/dashboard.png)


---

<<<<<<< HEAD
*Bridging intelligent automation with responsible AI and human oversight.*
=======
*Bridging intelligent automation with responsible AI and human oversight.*
>>>>>>> eb3d6383ab8460e8d73d3ab92d7e07c03e806948
