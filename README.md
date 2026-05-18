# Construction Intelligence Platform — ASEAN

A production-grade SaaS platform for tracking, analyzing, and forecasting construction projects across Southeast Asia using AI, web scraping, and multilingual NLP.

## 🏗️ Architecture

### Monorepo Structure

```
apps/
├── api/              # FastAPI backend
├── web/              # Next.js frontend  
├── worker/           # Celery workers
├── scraper/          # Scrapy + Playwright agents
└── ai-service/       # NLP + LLM services

packages/
├── shared-types/     # Shared TypeScript types
├── shared-utils/     # Common utilities
├── prompt-library/   # LLM prompts
└── localization/     # i18n translations

infrastructure/
├── docker/           # Docker configs
├── kubernetes/       # K8s manifests
├── terraform/        # IaC
└── monitoring/       # Observability
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- pnpm

### Local Development

```bash
# Clone repository
git clone https://github.com/omurajapan/aseanIQ.git
cd aseanIQ

# Install dependencies
pip install -r requirements.txt
pnpm install

# Start services
docker compose up

# Run API
cd apps/api
uvicorn main:app --reload

# Run Web
cd apps/web
pnpm dev
```

Visit:
- Frontend: http://localhost:3000
- API: http://localhost:8000/docs

## 📋 Features

### MVP
- ✅ Multilingual project scraping
- ✅ Project database (PostgreSQL)
- ✅ AI entity extraction (NER)
- ✅ Project lifecycle tracking
- ✅ Supplier recommendations
- ✅ PDF report generation
- ✅ Email alerts
- ✅ Dashboard search

### Enterprise
- 🔮 Satellite monitoring
- 🔮 Procurement forecasting
- 🔮 Graph intelligence
- 🔮 Predictive analytics

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js, TypeScript, Tailwind CSS |
| **Backend** | FastAPI, Python 3.11 |
| **Database** | PostgreSQL, Neo4j, Qdrant |
| **Cache** | Redis |
| **Workers** | Celery, Redis |
| **Scraping** | Scrapy, Playwright |
| **AI/ML** | Hugging Face, Transformers, Sentence Transformers |
| **Container** | Docker, Docker Compose |
| **Orchestration** | Kubernetes |
| **CI/CD** | GitHub Actions |
| **Infrastructure** | AWS (ECS/EKS, S3, RDS, SQS) |

## 🌐 Supported Countries

- Indonesia
- Thailand
- Vietnam
- Philippines
- Malaysia
- Singapore
- Cambodia
- Laos
- Myanmar
- Brunei

## 📊 Data Model

### Projects
- Project name, location (country/province/city)
- Budget (USD)
- Lifecycle stage (Identification → Delivery)
- Metadata and timestamps

### Entities
- Companies, suppliers, consultants
- Stock tickers for public companies
- Classification by industry

## 🔗 API Endpoints

```
GET  /projects           # List all projects
POST /projects           # Create project
GET  /projects/{id}      # Get project details
GET  /entities           # List entities
POST /entities           # Create entity
GET  /health             # Health check
```

## 🚢 Deployment

### AWS ECS
```bash
docker compose build
docker push ghcr.io/company/construction-api:latest
# Update ECS task definition
```

### Kubernetes
```bash
kubectl apply -f infrastructure/kubernetes/
kubectl rollout status deployment/construction-api
```

## 📝 Configuration

Set environment variables:

```
DATABASE_URL=postgresql://user:pass@localhost/construction_ai
REDIS_URL=redis://localhost:6379/0
SENDGRID_API_KEY=sg_...
```

## 🧪 Testing

```bash
# Unit tests
pytest tests/

# Integration tests
pytest tests/ -m integration

# Coverage
pytest --cov=apps tests/
```

## 📚 Documentation

- [API Reference](docs/api.md)
- [Database Schema](migrations/001_initial.sql)
- [Deployment Guide](docs/deployment.md)
- [Contributing Guidelines](CONTRIBUTING.md)

## 📄 License

MIT

## 👥 Authors

ASEAN Construction Intelligence Team

---

Built with ❤️ for Southeast Asia's construction industry.
