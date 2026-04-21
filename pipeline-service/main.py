from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models.customer import Customer
from services.ingestion import run_ingestion
import uvicorn
import sys
import os

# Add the current directory to sys.path to allow imports from models and services
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pipeline Service")


@app.post("/api/ingest")
def ingest_data():
    try:
        records_processed = run_ingestion()
        return {"status": "success", "records_processed": records_processed}
    except Exception as e:
        # Log the error for debugging
        print(f"Ingestion error: {e}")
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")


@app.get("/api/customers")
def get_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * limit
    total = db.query(Customer).count()
    customers = db.query(Customer).offset(offset).limit(limit).all()

    # Convert SQLAlchemy objects to dicts for clean response
    data = []
    for c in customers:
        data.append(
            {
                "customer_id": c.customer_id,
                "first_name": c.first_name,
                "last_name": c.last_name,
                "email": c.email,
                "phone": c.phone,
                "address": c.address,
                "date_of_birth": c.date_of_birth.isoformat()
                if c.date_of_birth
                else None,
                "account_balance": float(c.account_balance)
                if c.account_balance
                else 0.0,
                "created_at": c.created_at.isoformat() if c.created_at else None,
            }
        )

    return {"data": data, "total": total, "page": page, "limit": limit}


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return {
        "customer_id": customer.customer_id,
        "first_name": customer.first_name,
        "last_name": customer.last_name,
        "email": customer.email,
        "phone": customer.phone,
        "address": customer.address,
        "date_of_birth": customer.date_of_birth.isoformat()
        if customer.date_of_birth
        else None,
        "account_balance": float(customer.account_balance)
        if customer.account_balance
        else 0.0,
        "created_at": customer.created_at.isoformat() if customer.created_at else None,
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
