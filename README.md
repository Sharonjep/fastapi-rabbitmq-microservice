# FastAPI RabbitMQ Microservice

A lightweight order management microservice built with FastAPI for API handling, RabbitMQ for asynchronous message processing and a responsive with the system.

---
## Features

- Create and queue orders via REST API 
- Asynchronous order publishing using RabbitMQ
- System health check endpoint
- Built-in dashboard UI (HTML + Bootstrap)
- Auto-refreshing service health status
- Recent orders table with real-time UI updates
 
---
### Architecture

This project follows a simple microservice event-driven design:


**FastAPI**
Handles order submissions and health checks. Publishes messqges to RabbitMQ.

**RabbitMQ**
Acts as a message broker for asynchronous processing. Orders are placed into a durable queue (`orders_queue`) for consumption by a worker service.

**Dashboard UI**
A lightweigh interface for placing orders, viewing system status and previewing recent queued orders.

---
## Tech Stack 

| Component | Technology |
|-----------|-------------|
| Backend API | FastAPI (Python) |
| Message Broker | RabbitMQ |
| Frontend UI | HTML + Bootstrap + JS |
| Messaging Library | Pika |
| Runtime | Uvicorn |


## Project Structure

---

##  Setup & Installation

### Clone the repository

```bash
git clone https://github.com/your-username/fastapi-rabbitmq-microservice.git
cd fastapi-rabbitmq-microservice


python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt


docker run -d --hostname rabbit --name rabbitmq \
-p 5672:5672 -p 15672:15672 rabbitmq:3-management

uvicorn app.main:app --reload
