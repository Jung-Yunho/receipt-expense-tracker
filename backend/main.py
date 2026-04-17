import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Receipt Expense Tracker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# uploads 디렉터리 자동 생성
os.makedirs("uploads", exist_ok=True)

# data/expenses.json 초기화
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "expenses.json")
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        f.write("[]")


@app.get("/")
def root():
    return {"message": "Receipt Expense Tracker API is running"}
