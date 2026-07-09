<div align="center">

# 🧠 AI Case Study Generator Pro

### Turn any public GitHub repository into an investor-ready case study — in seconds.

<br/>

<!-- Animated SVG Header Suggestion:
     Use a typing-animation SVG (e.g. via readme-typing-svg.demolab.com) here, sequencing through:
     "Analyzing repository..." → "Extracting architecture..." → "Generating case study..." → "Done in 4.2s"
     Recommended: dark-background gradient banner (deep navy → violet), 1200x300px, centered logo mark. -->

<img src="./assets/banner-placeholder.png" alt="AI Case Study Generator Pro — Gradient Hero Banner" width="100%"/>

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Groq](https://img.shields.io/badge/Groq-Llama%203.1%2070B-F55036?style=for-the-badge&logo=data:image/svg+xml;base64,&logoColor=white)](https://groq.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](./LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=for-the-badge)](./CONTRIBUTING.md)

<br/>

[![Stars](https://img.shields.io/github/stars/yourusername/ai-case-study-generator-pro?style=social)](https://github.com/yourusername/ai-case-study-generator-pro/stargazers)
[![Forks](https://img.shields.io/github/forks/yourusername/ai-case-study-generator-pro?style=social)](https://github.com/yourusername/ai-case-study-generator-pro/network/members)
[![Issues](https://img.shields.io/github/issues/yourusername/ai-case-study-generator-pro)](https://github.com/yourusername/ai-case-study-generator-pro/issues)
[![Last Commit](https://img.shields.io/github/last-commit/yourusername/ai-case-study-generator-pro)](https://github.com/yourusername/ai-case-study-generator-pro/commits/main)
[![Visitors](https://api.visitorbadge.io/api/visitors?path=yourusername%2Fai-case-study-generator-pro&label=Visitors&countColor=%23263759)](https://visitorbadge.io/status?path=yourusername%2Fai-case-study-generator-pro)

<br/>

**[Live Demo](#-usage-examples)** • **[Documentation](#-api-documentation)** • **[Quick Start](#-installation-guide)** • **[Roadmap](#-future-roadmap)** • **[Contributing](#-contributing-guide)**

</div>

<br/>

> [!TIP]
> **Placeholder:** Insert a 10–15 second product GIF here showing a GitHub URL being pasted, the analysis spinner, and the finished case study rendering. A screen-capture tool like Kap or ScreenStudio at 1280×720 works well for this.
>
> `./assets/demo.gif`

<br/>

---

## 📖 Table of Contents

<details>
<summary>Click to expand</summary>

- [Why This Project Exists](#-why-this-project-exists)
- [Product Vision](#-product-vision)
- [Key Highlights](#-key-highlights)
- [Features](#-features)
- [Architecture](#-architecture)
- [Workflow Diagram](#-workflow-diagram)
- [Sequence Diagram](#-sequence-diagram)
- [Database Schema](#-database-schema)
- [API Request Flow](#-api-request-flow)
- [Folder Structure](#-folder-structure)
- [Installation Guide](#-installation-guide)
- [Environment Variables](#-environment-variables)
- [Configuration](#-configuration)
- [Usage Examples](#-usage-examples)
- [API Documentation](#-api-documentation)
- [Screenshots & UI Showcase](#-screenshots--ui-showcase)
- [AI Pipeline Explanation](#-ai-pipeline-explanation)
- [Performance Metrics](#-performance-metrics)
- [Security Features](#-security-features)
- [Error Handling Strategy](#-error-handling-strategy)
- [Scalability](#-scalability)
- [Future Roadmap](#-future-roadmap)
- [Contributing Guide](#-contributing-guide)
- [License](#-license)
- [Credits & Acknowledgements](#-credits--acknowledgements)
- [Contact](#-contact)

</details>

<br/>

## ✨ Introduction

**AI Case Study Generator Pro** is a backend platform that turns any public GitHub repository URL into a polished, structured case study document — the kind you'd normally pay a technical writer or content agency to produce.

Point it at a repo. The system pulls metadata, parses the README, detects the technology stack, identifies core features, and reconstructs an architectural narrative — then hands all of it to a large language model to synthesize a clean, professional write-up. Every generated case study is persisted to a database, remains fully editable after the fact, and can be exported to PDF with one click.

It's built for teams who need to explain *what a piece of software does and why it matters* — repeatedly, quickly, and consistently — without a writer in the loop every time.

<br/>

## 🎯 Why This Project Exists

Writing a good case study is slow. It requires someone to read the code, understand the architecture, figure out what's actually novel about it, and then translate all of that into prose a non-engineer can follow. Most teams either skip this step or do it once and never update it.

AI Case Study Generator Pro exists to close that gap:

- **Developer relations teams** need repeatable case studies for every project they showcase.
- **Open-source maintainers** want investor- and recruiter-facing summaries of their work without hiring a writer.
- **Agencies and consultancies** need to document client repositories at scale.
- **Portfolio builders** want their GitHub projects explained the way a Staff Engineer would explain them in a design review.

Instead of a blank page, you get a structured starting point in seconds — grounded in the actual contents of the repository, not a generic template.

<br/>

## 🚀 Product Vision

The long-term vision is a documentation layer that sits on top of any codebase and keeps its narrative in sync with its implementation — where "what does this project do" is always answerable in one click, whether the audience is an engineer, a recruiter, or an investor.

AI Case Study Generator Pro is the first building block toward that: repository-in, case-study-out, with a persistence layer that treats the generated narrative as a living document rather than a one-time export.

<br/>

## 🌟 Key Highlights

| | |
|---|---|
| ⚡ **Fast** | Full case study generation typically completes in a few seconds, powered by Groq's LPU inference for Llama 3.1 70B |
| 🧩 **Structured Output** | Every case study follows a consistent, professional format — not freeform LLM rambling |
| 💾 **Persistent & Editable** | Generated case studies are stored in SQLite and can be revisited, edited, and regenerated |
| 📄 **One-Click Export** | Turn any case study into a shareable PDF instantly |
| 🔌 **API-First** | Every capability is exposed as a REST endpoint — build your own frontend on top if you want |
| 🎨 **Clean Interface** | A responsive, minimal HTML/CSS interface with no framework bloat |

<br/>

## 🧰 Features

- **AI-Powered Repository Analysis** — submits repository content to an LLM with a purpose-built analysis prompt
- **Automatic Case Study Generation** — produces a structured narrative (overview, problem, solution, architecture, impact)
- **Repository Metadata Extraction** — stars, forks, primary language, license, topics, and contributor signals via the GitHub REST API
- **README Parsing** — extracts and summarizes the project's own documentation as generation context
- **Technology Stack Detection** — infers frameworks, languages, and tooling from repo signals
- **Feature Identification** — surfaces the repository's core functionality from code structure and docs
- **Architecture Understanding** — synthesizes a plain-language description of how the system fits together
- **SQLite-Backed Storage** — every case study persists via SQLAlchemy models
- **Full Edit Support** — revise any generated case study after the fact
- **One-Click PDF Download** — export a polished, shareable document
- **REST API** — every feature is available programmatically
- **Responsive Web Interface** — built in HTML5/CSS3, works cleanly on desktop and mobile
- **Structured Logging & Error Handling** — consistent error responses and traceable logs across the pipeline

<br/>

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Client["🖥️ Client Layer"]
        UI[Web Interface<br/>HTML5 + CSS3]
    end

    subgraph API["⚙️ FastAPI Application"]
        Router[API Routes]
        Validator[Request Validation]
        Service[Case Study Service]
    end

    subgraph Intelligence["🧠 Intelligence Layer"]
        GH[GitHub Repository<br/>Analyzer]
        Parser[README & Metadata<br/>Parser]
        LLM[Groq LLM Engine<br/>Llama 3.1 70B]
    end

    subgraph Persistence["💾 Persistence Layer"]
        ORM[SQLAlchemy ORM]
        DB[(SQLite Database)]
    end

    subgraph External["🌐 External Services"]
        GHAPI[GitHub REST API]
        GroqAPI[Groq Inference API]
    end

    subgraph Output["📤 Output Layer"]
        PDF[PDF Generator]
    end

    UI -->|HTTP Request| Router
    Router --> Validator
    Validator --> Service
    Service --> GH
    GH -->|Fetch repo data| GHAPI
    GH --> Parser
    Parser --> LLM
    LLM -->|Generate| GroqAPI
    LLM --> Service
    Service --> ORM
    ORM --> DB
    Service --> PDF
    PDF -->|Download| UI
    DB -->|Retrieve| Service
    Service -->|JSON Response| Router
    Router -->|Render| UI

    style Client fill:#1a1a2e,stroke:#7c3aed,color:#fff
    style API fill:#16213e,stroke:#0ea5e9,color:#fff
    style Intelligence fill:#0f3460,stroke:#f59e0b,color:#fff
    style Persistence fill:#1a1a2e,stroke:#10b981,color:#fff
    style External fill:#16213e,stroke:#ef4444,color:#fff
    style Output fill:#0f3460,stroke:#ec4899,color:#fff
```

<br/>

## 🔄 Workflow Diagram

```mermaid
flowchart LR
    A[📝 User submits<br/>GitHub URL] --> B{Valid repo<br/>& public?}
    B -->|No| C[❌ Return<br/>validation error]
    B -->|Yes| D[📡 Fetch repository<br/>metadata]
    D --> E[📄 Parse README<br/>content]
    E --> F[🔍 Detect tech stack<br/>& core features]
    F --> G[🧠 Build LLM prompt<br/>with context]
    G --> H[⚡ Generate case study<br/>via Groq Llama 3.1 70B]
    H --> I[💾 Persist to<br/>SQLite database]
    I --> J[✅ Return structured<br/>case study]
    J --> K{User wants<br/>to edit?}
    K -->|Yes| L[✏️ Update case study]
    L --> I
    K -->|No| M[📥 Export as PDF]

    style A fill:#7c3aed,color:#fff
    style H fill:#f59e0b,color:#000
    style I fill:#10b981,color:#000
    style M fill:#ec4899,color:#fff
```

<br/>

## 🔁 Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant API as FastAPI Server
    participant GH as GitHub REST API
    participant LLM as Groq (Llama 3.1 70B)
    participant DB as SQLite Database

    U->>API: POST /api/case-studies (repo_url)
    API->>API: Validate URL & rate limits
    API->>GH: GET /repos/{owner}/{repo}
    GH-->>API: Metadata, README, languages
    API->>API: Parse & structure repo context
    API->>LLM: Chat completion (analysis prompt + context)
    LLM-->>API: Structured case study draft
    API->>DB: INSERT case_study record
    DB-->>API: Persisted record with ID
    API-->>U: 201 Created (case study JSON)

    U->>API: PATCH /api/case-studies/{id}
    API->>DB: UPDATE case_study
    DB-->>API: Updated record
    API-->>U: 200 OK

    U->>API: GET /api/case-studies/{id}/pdf
    API->>DB: SELECT case_study
    DB-->>API: Record
    API->>API: Render PDF from template
    API-->>U: 200 OK (application/pdf)
```

<br/>

## 🗄️ Database Schema

```mermaid
erDiagram
    CASE_STUDY {
        int id PK
        string repo_url
        string repo_owner
        string repo_name
        string title
        text summary
        text problem_statement
        text solution_overview
        text architecture_notes
        json tech_stack
        json key_features
        string status
        datetime created_at
        datetime updated_at
    }

    REPOSITORY_SNAPSHOT {
        int id PK
        int case_study_id FK
        int stars
        int forks
        string primary_language
        text readme_raw
        json languages_breakdown
        string license
        datetime fetched_at
    }

    GENERATION_LOG {
        int id PK
        int case_study_id FK
        string model_used
        int tokens_used
        float latency_ms
        string status
        text error_message
        datetime created_at
    }

    CASE_STUDY ||--|| REPOSITORY_SNAPSHOT : "has one"
    CASE_STUDY ||--o{ GENERATION_LOG : "has many"
```

<br/>

## 📡 API Request Flow

```mermaid
flowchart TD
    Start([Incoming Request]) --> MW1[CORS Middleware]
    MW1 --> MW2[Logging Middleware]
    MW2 --> MW3[Exception Handler Wrapper]
    MW3 --> Route{Route Match}
    Route -->|/api/case-studies POST| Create[Create Case Study]
    Route -->|/api/case-studies/:id GET| Read[Retrieve Case Study]
    Route -->|/api/case-studies/:id PATCH| Update[Update Case Study]
    Route -->|/api/case-studies/:id/pdf GET| Export[Generate PDF]
    Route -->|/api/case-studies GET| List[List All Case Studies]

    Create --> Pipeline[Run Generation Pipeline]
    Pipeline --> Persist[(Write to DB)]
    Persist --> Resp1[JSON Response]

    Read --> Fetch[(Read from DB)]
    Fetch --> Resp2[JSON Response]

    Update --> Validate[Validate Payload]
    Validate --> Save[(Update DB Row)]
    Save --> Resp3[JSON Response]

    Export --> Load[(Load Case Study)]
    Load --> Render[Render PDF Template]
    Render --> Resp4[Binary PDF Stream]

    List --> Query[(Paginated Query)]
    Query --> Resp5[JSON Array Response]
```

<br/>

## 📁 Folder Structure

```
ai-case-study-generator-pro/
├── app/
│   ├── main.py                    # FastAPI app entrypoint
│   ├── api/
│   │   ├── routes/
│   │   │   ├── case_studies.py    # Case study CRUD endpoints
│   │   │   └── health.py          # Health check endpoint
│   │   └── dependencies.py        # Shared FastAPI dependencies
│   ├── core/
│   │   ├── config.py              # Settings & environment loading
│   │   ├── logging.py             # Structured logging setup
│   │   └── security.py            # Rate limiting & input sanitization
│   ├── services/
│   │   ├── github_service.py      # GitHub REST API integration
│   │   ├── llm_service.py         # Groq/Llama inference client
│   │   ├── analysis_service.py    # Repo parsing & feature detection
│   │   └── pdf_service.py         # PDF rendering
│   ├── models/
│   │   ├── case_study.py          # SQLAlchemy ORM models
│   │   └── schemas.py             # Pydantic request/response schemas
│   ├── db/
│   │   ├── session.py             # DB engine & session management
│   │   └── init_db.py             # Table creation / migrations
│   └── static/
│       ├── index.html             # Web interface
│       ├── css/style.css
│       └── js/app.js
├── tests/
│   ├── test_github_service.py
│   ├── test_llm_service.py
│   └── test_api_routes.py
├── assets/                        # README images, banners, GIFs
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

<br/>

## ⚙️ Installation Guide

### Prerequisites

- Python 3.10 or higher
- A [Groq API key](https://console.groq.com/)
- A [GitHub Personal Access Token](https://github.com/settings/tokens) (optional, raises rate limits)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ai-case-study-generator-pro.git
cd ai-case-study-generator-pro

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Fill in GROQ_API_KEY and other values (see below)

# 5. Initialize the database
python -m app.db.init_db

# 6. Run the development server
uvicorn app.main:app --reload --port 8000
```

The app will be available at `http://localhost:8000`.

<details>
<summary><strong>🐳 Run with Docker instead</strong></summary>

```bash
docker-compose up --build
```

</details>

<br/>

## 🔑 Environment Variables

| Variable | Required | Description | Default |
|---|---|---|---|
| `GROQ_API_KEY` | ✅ Yes | API key for Groq's Llama 3.1 70B inference | — |
| `GITHUB_TOKEN` | ⚙️ Recommended | GitHub PAT to raise API rate limits | `None` |
| `DATABASE_URL` | ❌ No | SQLAlchemy connection string | `sqlite:///./case_studies.db` |
| `APP_ENV` | ❌ No | `development` \| `staging` \| `production` | `development` |
| `LOG_LEVEL` | ❌ No | `DEBUG` \| `INFO` \| `WARNING` \| `ERROR` | `INFO` |
| `RATE_LIMIT_PER_MINUTE` | ❌ No | Max requests per client per minute | `20` |
| `CORS_ORIGINS` | ❌ No | Comma-separated list of allowed origins | `*` |
| `MAX_README_TOKENS` | ❌ No | Truncation limit for README ingestion | `4000` |

<br/>

## 🛠️ Configuration

Configuration is centralized in `app/core/config.py` using a Pydantic `BaseSettings` class, so every environment variable above is validated and typed at startup. Invalid or missing required configuration fails fast with a clear error rather than surfacing as a runtime exception mid-request.

<br/>

## 💻 Usage Examples

### Generate a case study

```bash
curl -X POST http://localhost:8000/api/case-studies \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/tiangolo/fastapi"}'
```

### Retrieve a case study

```bash
curl http://localhost:8000/api/case-studies/1
```

### Edit a case study

```bash
curl -X PATCH http://localhost:8000/api/case-studies/1 \
  -H "Content-Type: application/json" \
  -d '{"summary": "Updated summary text..."}'
```

### Export as PDF

```bash
curl -o case_study.pdf http://localhost:8000/api/case-studies/1/pdf
```

<br/>

## 📚 API Documentation

FastAPI generates interactive API docs automatically:

- **Swagger UI** → `http://localhost:8000/docs`
- **ReDoc** → `http://localhost:8000/redoc`

### Core Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/case-studies` | Generate a new case study from a GitHub repo URL |
| `GET` | `/api/case-studies` | List all generated case studies (paginated) |
| `GET` | `/api/case-studies/{id}` | Retrieve a single case study |
| `PATCH` | `/api/case-studies/{id}` | Edit fields of an existing case study |
| `DELETE` | `/api/case-studies/{id}` | Delete a case study |
| `GET` | `/api/case-studies/{id}/pdf` | Export a case study as a downloadable PDF |
| `GET` | `/health` | Service health check |

<br/>

## 🖼️ Screenshots & UI Showcase

> [!NOTE]
> Replace these placeholders with real captures before publishing.

| Home / Submission View | Generated Case Study View |
|---|---|
| `./assets/screenshot-home.png` | `./assets/screenshot-result.png` |

| Edit Mode | PDF Export Preview |
|---|---|
| `./assets/screenshot-edit.png` | `./assets/screenshot-pdf.png` |

**Demo GIF placeholder:** `./assets/demo-workflow.gif` — full generation flow, 10–15 seconds, no audio needed.

<br/>

## 🧠 AI Pipeline Explanation

The generation pipeline is a linear, four-stage process by design — it favors predictability over cleverness, since the output needs to be structurally consistent every time:

1. **Ingestion** — `github_service.py` fetches repository metadata, README contents, and language breakdown via the GitHub REST API.
2. **Signal Extraction** — `analysis_service.py` parses the raw README and metadata into structured signals: detected frameworks, stated features, and any architectural language already present in the docs.
3. **Prompt Construction** — those signals are assembled into a single, tightly-scoped prompt with an explicit output schema, rather than an open-ended "write about this repo" instruction.
4. **Generation** — `llm_service.py` sends the prompt to Groq's Llama 3.1 70B endpoint and parses the response into the case study's structured fields (summary, problem, solution, architecture, tech stack, features).

This keeps hallucination risk low: the model is reasoning over content that was actually extracted from the repository, not inventing details from a repo name alone.

<br/>

## 📊 Performance Metrics

| Metric | Typical Value |
|---|---|
| End-to-end generation time | ~3–6 seconds |
| GitHub metadata fetch | ~200–400 ms |
| LLM inference (Groq Llama 3.1 70B) | ~1.5–3 seconds |
| PDF export | <1 second |
| Concurrent request handling | Async I/O via FastAPI + Uvicorn workers |

> Benchmarks vary with repository size, README length, and Groq API load. Replace with your own measured numbers before publishing.

<br/>

## 🔒 Security Features

- **Input validation** on every incoming repo URL via Pydantic schemas
- **Rate limiting** per client to prevent API abuse and Groq quota exhaustion
- **No secrets in source** — all credentials load from environment variables, never hardcoded
- **CORS configuration** restricted to explicit origins in production
- **Public-repo-only analysis** — no credential handling for private repository access
- **Sanitized error responses** — internal stack traces are never returned to the client

<br/>

## 🧯 Error Handling Strategy

All exceptions are caught by a centralized FastAPI exception handler that returns a consistent JSON error shape:

```json
{
  "error": "GitHubRepoNotFoundError",
  "message": "Repository not found or is private.",
  "status_code": 404
}
```

- **Upstream failures** (GitHub API, Groq API) are caught and translated into typed application exceptions rather than bubbling up as raw HTTP errors.
- **Structured logging** records every request, generation attempt, and failure with a correlation ID for traceability.
- **Retries with backoff** are applied to transient upstream failures (timeouts, 5xx responses).

<br/>

## 📈 Scalability

The current SQLite-based setup is intentionally simple for local development and small deployments. The architecture is designed to scale outward without a rewrite:

- **Database** — SQLAlchemy's engine abstraction means swapping `DATABASE_URL` to PostgreSQL requires no model changes.
- **Stateless API layer** — the FastAPI app holds no in-memory session state, so it can be horizontally scaled behind a load balancer.
- **Async-first I/O** — GitHub and Groq calls are async, allowing the server to handle many concurrent generations without blocking.
- **Caching opportunity** — repository metadata fetches are natural candidates for a Redis cache layer to reduce redundant GitHub API calls.

<br/>

## 🗺️ Future Roadmap

- [ ] PostgreSQL support as a drop-in production database option
- [ ] Multi-model support (add Claude, GPT-4, and open-weight alternatives alongside Groq)
- [ ] Batch generation for multiple repositories in one request
- [ ] Team workspaces with shared case study libraries
- [ ] Custom export templates (Notion, Markdown, HTML, branded PDF themes)
- [ ] Webhook support to auto-regenerate case studies on repo updates
- [ ] Private repository support via OAuth
- [ ] Public gallery / showcase mode for generated case studies

<br/>

## 🤝 Contributing Guide

Contributions are welcome. To get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes and add tests where relevant
4. Run the test suite: `pytest`
5. Commit with a clear message and open a pull request

Please open an issue first for large or breaking changes so the direction can be discussed before significant work goes in.

<br/>

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for details.

<br/>

## 🙏 Credits & Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [Groq](https://groq.com/) for high-throughput Llama 3.1 70B inference
- [GitHub REST API](https://docs.github.com/en/rest) for repository intelligence
- [SQLAlchemy](https://www.sqlalchemy.org/) for the ORM layer

<br/>

## 📬 Contact : 03277609276

**Maintainer:** Rana Umar Draz
📧 ranaumar91920@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/rana-umar-draz-95951733b?utm_source=share_via&utm_content=profile&utm_medium=member_android) 

---

<div align="center">

### ⭐ If this project is useful to you, consider giving it a star.

<sub>Built with FastAPI, Groq, and a genuine dislike of writing case studies by hand.</sub>

</div>
