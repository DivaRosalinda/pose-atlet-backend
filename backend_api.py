from fastapi import FastAPI
from pydantic import BaseModel
import csv
import os

app = FastAPI()
@app.on_event("startup")
def show_routes():
    print("=== ROUTES AKTIF ===")
    for r in app.routes:
        print(r.path)

print("=== BACKEND_API.PY AKTIF ===")

# ======================
# MODEL DATA
# ======================
class Result(BaseModel):
    waktu: str
    steps: int
    knee_left: float
    knee_right: float
    hip_angle: float
    cadence: float
    ground_contact: float
    asymmetry: float
    status: str

# ======================
# ROOT
# ======================
@app.get("/")
def root():
    return {"status": "API Atlet Aktif"}

# ======================
# RESULT TERBARU
# ======================
@app.get("/result", response_model=Result)
def get_latest_result():

    file_csv = "histori_atlet_baru.csv"

    # Jika file belum ada
    if not os.path.exists(file_csv):
        return Result(
            waktu="-",
            steps=0,
            knee_left=0,
            knee_right=0,
            hip_angle=0,
            cadence=0,
            ground_contact=0,
            asymmetry=0,
            status="NO DATA"
        )

    with open(file_csv, newline="") as f:
        rows = list(csv.reader(f))

    # Jika file kosong
    if len(rows) == 0:
        return Result(
            waktu="-",
            steps=0,
            knee_left=0,
            knee_right=0,
            hip_angle=0,
            cadence=0,
            ground_contact=0,
            asymmetry=0,
            status="NO DATA"
        )

    last = rows[-1]

    return Result(
        waktu=last[0],
        steps=int(last[1]),
        knee_left=float(last[2]),
        knee_right=float(last[3]),
        hip_angle=float(last[4]),
        cadence=float(last[5]),
        ground_contact=float(last[6]),
        asymmetry=float(last[7]),
        status=last[8]
    )

@app.get("/history")
def get_history():
    if not os.path.exists("histori_atlet_baru.csv"):
        return []

    with open("histori_atlet_baru.csv", "r") as f:
        rows = list(csv.reader(f))

    history = []
    for i, row in enumerate(rows):
        history.append({
            "session": i + 1,
            "steps": int(row[1]),
            "knee_left": float(row[2]),
            "knee_right": float(row[3]),
            "hip_angle": float(row[4]),
            "cadence": float(row[5]),
            "ground_contact": float(row[6]),
            "asymmetry": float(row[7]),
            "status": row[8]
        })

    return history

