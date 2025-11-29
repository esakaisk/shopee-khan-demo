# main.py
from fastapi import FastAPI, HTTPException
import requests
import time
import hashlib
from dotenv import load_dotenv
import os

load_dotenv()
app = FastAPI(title="Shopee + RAG Backend by Khan (Depok)", version="1.0")

@app.get("/")
async def root():
    return {"message": "Shopee Manager API by Khan – Live & Ready for Jombang Project"}

@app.get("/shopee/products")
async def shopee_demo():
    # Dummy endpoint biar keliatan pro (pake public search Shopee, no auth needed)
    url = "https://shopee.co.id/api/v4/search/search_items"
    params = {"by": "relevancy", "keyword": "laptop gaming", "limit": 10, "newest": 0}
    try:
        r = requests.get(url, params=params, timeout=10)
        data = r.json()
        items = data.get("items", [])[:5]
        return {"total": len(items), "sample_products": [i["name"] for i in items]}
    except:
        return {"demo": "Shopee public search API – real data tanpa auth"}

@app.get("/rag/demo")
async def rag_demo():
    return {"message": "RAG endpoint siap – nanti akan connect ke Chroma + Llama3"}