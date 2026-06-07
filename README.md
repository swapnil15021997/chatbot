# Chatbot

A FastAPI-based chatbot with AI-powered responses using Hugging Face Transformers and Redis-backed session memory.

## Features

- AI-powered chat responses via Hugging Face Transformers
- Session-based chat history stored in Redis
- Rate limiting (5 requests/minute per client)
- Web UI with Jinja2 templates

## Requirements

- Python 3.9+
- Redis server

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows**: `venv\Scripts\activate`
- **Linux/macOS**: `source venv/bin/activate`

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Redis

Ensure Redis is running on `localhost:6379` (default). You can install Redis via:

- **Windows**: Use [Memurai](https://www.memurai.com/) or WSL
- **Linux**: `sudo apt install redis-server`
- **macOS**: `brew install redis`

### 5. Configure environment

Copy the example environment file and edit as needed:

```bash
# Create .env file (see Environment Variables section below)
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

The app will be available at `http://localhost:8000`.

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `REDIS_HOST` | `localhost` | Redis server host |
| `REDIS_PORT` | `6379` | Redis server port |
| `SESSION_TTL` | `3600` | Session expiry in seconds |

## Usage

- Open `http://localhost:8000` in your browser
- Send a POST request to `/chat` with JSON body:

```json
{
  "session_id": "user-123",
  "message": "Hello!"
}
```
