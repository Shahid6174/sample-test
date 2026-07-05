from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
import time
import uuid

app = FastAPI()

# Allowed CORS Origin
origins = [
    "https://dash-b9qy49.example.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware to add required headers
class CustomMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.perf_counter()

        response = await call_next(request)

        process_time = time.perf_counter() - start_time

        response.headers["X-Request-ID"] = str(uuid.uuid4())
        response.headers["X-Process-Time"] = f"{process_time:.6f}"

        return response


app.add_middleware(CustomMiddleware)


@app.get("/stats")
async def get_stats(values: str = Query(...)):
    try:
        nums = [int(x.strip()) for x in values.split(",")]

        count = len(nums)
        total = sum(nums)
        minimum = min(nums)
        maximum = max(nums)
        mean = total / count

        return {
            "email": "22f3002821@ds.study.iitm.ac.in",   # Replace this
            "count": count,
            "sum": total,
            "min": minimum,
            "max": maximum,
            "mean": mean
        }

    except Exception:
        return {"error": "Invalid input"}