import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="Internship Matcher")

@app.get("/health")
def health():
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conn:
            # TODO: run the query "SELECT 1" using conn.execute(...)
            ...
    except psycopg.OperationalError:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok", "database": "connected"}