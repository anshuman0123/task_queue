# Task Queue Project

This project demonstrates a simple task queue system using Python, Redis, Dramatiq, and Server-Sent Events (SSE).

## Overview

- **Task Submission:**  
    Users submit tasks (e.g., sending emails) via the `/send-email` HTTP endpoint.
- **Task Queue:**  
    Submitted tasks are enqueued in Redis.
- **Worker Processing:**  
    A Dramatiq actor (worker) picks up tasks from the Redis queue, processes them, and stores results in both Redis (backend) and Redis Pub/Sub.
- **Real-Time Updates:**  
    Clients connect to a listening SSE endpoint (via `index.html`) to receive real-time updates. The backend fans out messages from Redis Pub/Sub to all connected clients.

## Components

- **main.py:**  
    - Defines HTTP endpoints (`/send-email`, SSE endpoint).
    - Handles client connections and message broadcasting.
    - Integrates with Redis Pub/Sub for real-time messaging.

- **tasks.py:**  
    - Contains Dramatiq actor(s) for processing queued tasks.
    - Handles task logic (e.g., sending emails).
    - Publishes results to Redis backend and Pub/Sub.

- **index.html:**  
    - Simple frontend to connect to the SSE endpoint and display real-time task updates.

## Usage

1. **Start Redis server.**
2. **Run the Dramatiq worker:**
     ```bash
     dramatiq tasks
     ```
3. **Start the web server:**
     ```bash
     uvicorn main:app --port 8000 --reload
     ```
4. **Open `index.html` in your browser** to listen for real-time updates.
5. **Submit tasks** via the `/send-email` endpoint (e.g., using `curl` or Postman):
     ```bash
     curl -X POST http://localhost:8000/send-email -d '{"to":"user@example.com","subject":"Hello"}' -H "Content-Type: application/json"

        # Example with cookie
        curl -X POST http://localhost:8000/send-email \
          -d '{"to":"user@example.com","subject":"Hello"}' \
          -H "Content-Type: application/json" \
          --cookie "user_id=test-user-123"
     ```

## How It Works

1. **Task Submission:**  
     `/send-email` endpoint enqueues a task in Redis.
2. **Task Processing:**  
     Dramatiq worker picks up the task, processes it, and publishes the result to Redis backend and Pub/Sub.
3. **Real-Time Notification:**  
     The SSE endpoint listens to Redis Pub/Sub and pushes updates to all connected clients.

## Requirements

- Python 3.x
- Redis
- Dramatiq
- FastAPI
- Redis-py

## License

MIT License