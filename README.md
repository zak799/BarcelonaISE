# Barcelona ISE competition entry

Developed by Zakariya and Muhammad.
An AI smart home assistant designed to support Martin's safety and QoL. The system uses sensors, camera-based monitoring, voice interaction and an AI assistant to provide a more responsive home environment.
It is paired with a dashboard for Martin's wife/carer to monitor him.

---
> [!IMPORTANT]
> **This project was a score of 0.5 away from winning the trip to Barcelona, half a mark.**

---
> [!CAUTION]
> This project is a prototype. Camera-based fall detection and other safety-related features require extensive testing and validation before they can be relied upon in real-world situations.
> The system should not replace official equipment used for automated home care.

---

## Project structure

```text
./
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
| `main.py` | Server entry point. |
| `config.py` | Application settings, model paths and API configuration. |
| `state.py` | Globally shared application states. |
| `ai/` | Language model inference, conversation handling and voice interaction processing. |
| `api/` | FastAPI endpoints for communication between core components. |
| `camera/` | Image processing, motion detection and object tracking. |
| `dashboard/` | Web-based monitoring interface. |
| `rugby/` | Rugby API for data retrieval. |
| `sensors/` | Sensor data processing and management. |

## Requirements

- Python 3.10 or later - 3.12 reccommended.
- A compatible machine for running the LLM.
- A microphone for voice input.
- Any audio output device for TTS.
- The Raspberry Pi and connected sensors.

### Hardware (Sensors):
- Pi Camera Module 2 NoIR
- SR5U5 PIR Motion Sensor

View `pyproject.toml` for required dependencies. 


## Model files

The AI components require two model resources.

### Qwen3-8B

Download the **Qwen3-8B Q4_K_M GGUF** model and place it inside the `models/` directory.

Expects a GGUF filename ending in:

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
git clone https://github.com/zak799/BarcelonaISE.git
cd BarcelonaISE
```

### Create the virtual environment

```bash
uv venv
```

Activate the environment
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

### llama-cpp-python

`llama-cpp-python` may require additional build configuration depending on your hardware and operating system.

Install it with the correct backend and build options for your machine. Refer to the [llama-cpp-python documentation](https://github.com/abetlen/llama-cpp-python) for installation instructions.

## Running the application

Start the server:

```bash
uv run main.py
```

---

## Endpoints

### Web dashboard

Access the dashboard at:

`http://localhost:8000/dashboard`

### API Health

View API Health at:

`http://localhost:8000/health`

---

## API authentication

(Not really) "Protected" API endpoints use API-key auth.

Include the configured key in the `X-API-Key` HTTP request header:

```http
X-API-Key: ...
```

## Overview

Designed around a clean and modularised architecture

- **The AI assistant** Uses the Qwen3-8B LLM to processes AI based interactions.

- **Sensors** collect environmental and motion-related information.-
- **Camera processing** analyses incoming images and tracks detected movement.
- **Voice processing** processes voice interaction through STT (Speech-To-Text).

- **API** provides communication between the Raspberry Pi, AI server and dashboard.
- **Dashboard** provides a UI for Martin's wife/carers to remotely monitor him.

The smart home system is intended to support Martin's by focusing on his wants and needs, his independence and active care, respectively.
