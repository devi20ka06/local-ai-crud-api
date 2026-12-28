# Local AI-Powered CRUD API

## Project Description
A REST API built using FastAPI, SQLite and Ollama.
It supports CRUD operations and local AI question answering.

## Technologies Used
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2

## Features
- Create Notes
- Read Notes
- Update Notes
- Delete Notes
- AI Question Answering
- Save AI Chat History
- Background Service using systemd
- Automatic Service Restart

## API Endpoints
- GET /
- POST /notes
- GET /notes
- PUT /notes/{note_id}
- DELETE /notes/{note_id}
- POST /ai/ask

## Installation
1. Create a virtual environment.
2. Install packages using requirements.txt.
3. Install Ollama and pull the llama3.2:1b model.
4. Run the FastAPI application.

## Run Application
uvicorn main:app --reload

## API Documentation
http://127.0.0.1:8000/docs
