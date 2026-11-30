# Martin's Story AI

A modular Python-based smart home assistant designed to support Martin's independence, safety and quality of life. The system combines local sensors, camera-based monitoring, voice interaction and an AI assistant to provide a more responsive home environment.

## Project structure

The project is separated into modules so that individual components can be developed, maintained and tested independently.

```text
martins_story_modular/
├── main.py
├── config.py
├── state.py
├── requirements.txt
├── models/
│   ├── Qwen3-8B-Q4_K_M.gguf
│   └── vosk-model-small-en-us-0.15/
├── ai/
│   ├── __init__.py
│   ├── llm.py
│   ├── conversation.py
│   └── voice.py
├── api/
│   ├── __init__.py
│   ├── common.py
│   ├── routes.py
│   ├── camera.py
│   ├── chat.py
│   ├── dashboard.py
│   ├── sensors.py
│   └── voice.py
├── camera/
│   ├── __init__.py
│   ├── detection.py
│   └── tracking.py
├── dashboard/
│   ├── __init__.py
│   └── html.py
├── rugby/
│   ├── __init__.py
│   └── matches.py
└── sensors/
    ├── __init__.py
    └── manager.py
```

### Module overview

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point and service initialisation. |
| `config.py` | Application settings, model paths and API configuration. |
| `state.py` | Shared application state. |
| `ai/` | Language model inference, conversation handling and voice processing. |
| `api/` | FastAPI endpoints for communication between system components. |
| `camera/` | Image processing, motion detection and object tracking. |
| `dashboard/` | Web-based monitoring interface. |
| `rugby/` | Rugby fixture and match-result retrieval. |
| `sensors/` | Sensor data processing and management. |

## Requirements

- Python 3.10 or later.
- A compatible machine for running the Qwen language model.
- A microphone for voice input.
- A speaker or audio output device for spoken responses.
- The Raspberry Pi and connected sensors for hardware-based monitoring.

The project uses several Python packages, including FastAPI, Uvicorn, OpenCV, NumPy, Vosk, gTTS, Pygame and `llama-cpp-python`.

## Model files

The AI components require two model resources.

### Qwen3-8B

Download the **Qwen3-8B Q4_K_M GGUF** model and place it inside the `models/` directory.

The application expects a GGUF filename ending in:

`Q4_K_M.gguf`

### Vosk speech recognition

Download and extract the Vosk English small model into:

`models/vosk-model-small-en-us-0.15/`

The extracted directory should contain the model files directly, rather than another nested copy of the directory.

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

### Install uv

If you do not already have uv installed, follow the [official installation instructions](https://docs.astral.sh/uv/getting-started/installation/).

### Clone the repository

```bash
git clone <repository-url>
cd martins_story_modular
```

### Create the virtual environment

```bash
uv venv
```

Activate it if you want to use the environment directly:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
uv sync
```

This installs the dependencies defined in `pyproject.toml` and synchronises the virtual environment.

### llama-cpp-python

`llama-cpp-python` may require additional build configuration depending on your hardware and operating system.

Install it with the appropriate backend and build options for your machine. Refer to the [llama-cpp-python documentation](https://github.com/abetlen/llama-cpp-python) for installation instructions.

## Running the application

Start the application using:

```bash
uv run main.py
```

The FastAPI server listens on port `8000` by default.

### Web dashboard

Access the monitoring dashboard at:

`http://localhost:8000/dashboard`

### Health check

Check whether the API is responding at:

`http://localhost:8000/health`

## API authentication

Protected API endpoints use API-key authentication.

Include the configured key in the `X-API-Key` HTTP request header:

```http
X-API-Key: your-api-key
```

Requests without a valid API key will be rejected by protected endpoints.

## System overview

Martin's Story AI is designed around a modular architecture:

1. **Sensors** collect environmental and motion-related information.
2. **Camera processing** analyses incoming images and tracks detected movement.
3. **The API** provides communication between the Raspberry Pi, AI server and dashboard.
4. **The AI assistant** processes conversations and generates responses using Qwen3-8B.
5. **Voice processing** converts spoken input into text and generates spoken responses.
6. **The dashboard** provides a central interface for monitoring system activity.

The system is intended to support Martin's everyday life while providing additional awareness of activity within the home.

## Development status

This project is a prototype. Camera-based fall detection and other safety-related features require extensive testing and validation before they can be relied upon in real-world care situations.

The system should not replace appropriate supervision, dedicated safety equipment or emergency services.