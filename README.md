# Backend Assessment: FastAPI Pipeline

This project consists of three services:
1. **PostgreSQL**: Database storing customer data.
2. **Mock Server (Flask)**: Serves mock customer data with pagination.
3. **Pipeline Service (FastAPI)**: Ingests data from the Mock Server into PostgreSQL using the `dlt` library and provides endpoints to query the data.

## Project Structure
- `mock-server/`: Flask application serving customer data from `data/customers.json`.
- `pipeline-service/`: FastAPI application handling data ingestion and querying.
- `docker-compose.yml`: Orchestrates all services.

## Setup and Running

1. **Start all services**:
   ```bash
   docker-compose up --build -d
   ```

2. **Test Flask Mock Server**:
   ```bash
   curl http://localhost:5000/api/customers?page=1&limit=5
   ```

3. **Trigger Data Ingestion**:
   ```bash
   curl -X POST http://localhost:8000/api/ingest
   ```

4. **Query Ingested Customers**:
   ```bash
   curl "http://localhost:8000/api/customers?page=1&limit=5"
   ```

5. **Get Single Customer**:
   ```bash
   curl http://localhost:8000/api/customers/100001
   ```

## Endpoints

### Pipeline Service (Port 8000)
- `POST /api/ingest`: Fetches all data from the Mock Server (paginated) and upserts them into Postgres using `dlt`.
- `GET /api/customers`: Returns a paginated list of customers from the database.
- `GET /api/customers/{id}`: Returns a single customer by ID.

### Mock Server (Port 5000)
- `GET /api/customers`: Returns paginated mock customer data.
- `GET /api/customers/{id}`: Returns a single mock customer.
- `GET /api/health`: Health check endpoint.
