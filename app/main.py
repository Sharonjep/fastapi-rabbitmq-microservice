from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.queue import publish_order

app = FastAPI(title="Order Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

class OrderIn(BaseModel):
    customer_id: str = Field(..., min_length=1)
    sku: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("order_dashboard.html", {"request": request})

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/orders")
async def create_order(order: OrderIn):
    ok = publish_order(order.model_dump())
    if not ok:
        raise HTTPException(status_code=503, detail="Queue unavailable")
    return {"status": "queued"}
