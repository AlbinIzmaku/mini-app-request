# Mini Distributed Task Processing App

FastAPI + Celery + Redis + Docker Compose


## Overview

This project is a lightweight demonstration of a distributed background processing system using:

FastAPI for the API layer
Celery for asynchronous task processing
Redis as a message broker and result backend
Docker Compose for containerized orchestration
A simple frontend (HTML + JavaScript) for user interaction

The application allows users to submit a job that is split into multiple parallel tasks, processed asynchronously, and tracked in real time.


## Features

- Start background jobs via REST API
- Parallel task execution using Celery workers
- Track task progress using polling
- Track task progress using polling
- Fully containerized with Docker Compose


## How it Works

- Fully containerized with Docker Compose
- User submits a number through the frontend
- FastAPI endpoint (/start-job/) creates multiple Celery tasks
- Each task performs a computation (e.g., square calculation)
- Frontend polls /job-status/{task_id} to display progress and results


## Project Structure

mini-app-request/
│
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI app
│   │   ├── tasks.py          # Celery tasks
│   │   ├── celery_worker.py  # Celery worker setup
│   │   └── __init__.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   └── index.html            # Simple UI
│
├── docker-compose.yml
└── README.md

## Technologies Used

- FastAPI
- Celery
- Redis
- Docker & Docker Compose
- HTML / JavaScript


## Getting Stared

### Prerequisites

- Docker 
- Docker Compose

### Run the Application

- docker-compose up --build

### Access the App

## frontend
frontend/index.html

## API runs
docker-compose up --build