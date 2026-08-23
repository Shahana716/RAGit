# RAGit Database Setup

RAGit uses PostgreSQL with the pgvector extension for storing document chunks and their embeddings.

## 1. Database Configuration

The Docker PostgreSQL setup uses:

- PostgreSQL: 16
- Image: `pgvector/pgvector:pg16`
- Container: `ragit-postgres`
- Database: `ragit_db`
- User: `ragit`
- Password: `ragit_password`
- Port: `5432`

## 2. Start PostgreSQL + pgvector

From the `backend` directory:

```powershell
docker compose up -d