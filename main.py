from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import data

app = FastAPI()

# Allow Mini Program to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.get("/student/{student_id}")
def get_student(student_id: int):
    for s in data.students:
        if s["id"] == student_id:
            return s
    return {"error": "Student not found"}

@app.get("/schedule/{student_id}")
def get_schedule(student_id: int):
    return [s for s in data.schedules if s["student_id"] == student_id]

@app.get("/records/{student_id}")
def get_records(student_id: int):
    return [r for r in data.records if r["student_id"] == student_id]

@app.get("/payments/{student_id}")
def get_payments(student_id: int):
    return [p for p in data.payments if p["student_id"] == student_id]

@app.post("/pay/{student_id}/{hours}")
def add_payment(student_id: int, hours: int):
    new_payment = {
        "student_id": student_id,
        "date": "2026-02-18",
        "hours": hours,
        "amount": hours * 80
    }
    data.payments.append(new_payment)
    return {"status": "success", "payment": new_payment}
