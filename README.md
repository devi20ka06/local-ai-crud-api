# Local AI-Powered CRUD API

**Student Name:** Devika B.

## Project Description

This project is a Local AI-Powered CRUD API developed using Python, FastAPI, SQLite, and Ollama.

It allows users to create, read, update, and delete notes. It also provides a local AI question-answering endpoint using the Llama 3.2 model and stores questions and answers in the database.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2 (1B)
- Linux (Ubuntu on WSL)
- systemd

## Features

- Create Notes
- Read All Notes
- Read a Single Note
- Update Notes
- Delete Notes
- Local AI Question Answering
- Save AI Questions and Answers
- View AI Chat History
- Automatic Service Restart using systemd
- Service Logs using journalctl

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| POST | `/notes` | Create a note |
| GET | `/notes` | Get all notes |
| GET | `/notes/{note_id}` | Get a specific note |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/ai/ask` | Ask a question to local AI |
| GET | `/ai/history` | View saved AI history |

## AI Model Used

**Model:** Llama 3.2 (1B)

The Llama 3.2 1B model is used through Ollama. It is a lightweight model that can run locally and provide AI answers without depending on a cloud-based AI API.

## Installation

1. Open the Ubuntu Linux terminal.
2. Navigate to the project folder:

   `cd ~/local-ai-crud`

3. Create and activate a virtual environment:

   `python3 -m venv venv`

   `source venv/bin/activate`

4. Install the required packages:

   `pip install -r requirements.txt`

5. Install Ollama and download the model:

   `ollama pull llama3.2:1b`

## Run Application

Activate the virtual environment and run:

`uvicorn main:app --host 0.0.0.0 --port 8000`

## systemd Service

The application runs as a Linux systemd service.

- Service file: `local-ai-crud.service`
- Automatic restart is enabled.
- Service status can be checked using:

  `sudo systemctl status local-ai-crud`

- Service logs can be viewed using:

  `sudo journalctl -u local-ai-crud -n 30 --no-pager`

## Problem Faced and Solution

**Problem:** When the Ollama service is unavailable, the AI endpoint cannot generate an answer.

**Solution:** Exception handling was implemented using HTTPException. The API returns HTTP 503 with a clear error message when Ollama is unavailable, instead of crashing the application.

## Screenshots

The `screenshots` folder contains the following project evidence:

1. Ollama model list and model response.
2. Swagger API documentation with a successful request.
3. AI question and answer with the corresponding AI history.
4. systemd service automatic restart status.
5. journalctl service logs.

## API Documentation

After starting the application, open:

`http://127.0.0.1:8000/docs`