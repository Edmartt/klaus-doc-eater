# Klaus Doc Eater

An experimental project that aims to make a Large Language Model (LLM) read PDF
files and extract information from them.

> **Learning project.** This repository is built through self-taught
> experimentation, not by an expert. The goal is to learn by doing and to scale
> the project step by step toward reliable PDF reading and information
> extraction. Expect rough edges, evolving APIs and opinionated experiments.

## Current state

The project currently provides the backend foundation:

- FastAPI HTTP API.
- Hexagonal architecture (ports and adapters).
- Streaming text responses from a local Ollama model via `POST /api/v1/content`.
- PDF uploads via `POST /api/v1/documents`, validated by extension, content type
  and `%PDF-` signature.
- Azure Blob Storage document storage with UUID filenames.
- Typed configuration loaded from environment variables.
- Domain errors (`LLMUnavailableError`, `LLMUpstreamError`) translated to HTTP
  `503` / `502`.

PDF upload and Azure Blob Storage are implemented; text parsing and extraction
are **not implemented yet** and are the next milestones (see
[Roadmap](#roadmap)).

## Architecture

The code follows a ports-and-adapters (hexagonal) layout:

```
.
├── config.py                  # Typed settings (pydantic-settings)
├── run.py                     # ASGI entrypoint (uvicorn run:app)
└── src/
    ├── __init__.py            # FastAPI app factory
    ├── starter.py             # Composition root (wiring)
    ├── core/
    │   ├── application/       # Use cases (ChatService, UploadDocument)
    │   ├── domain/            # Document rules and validation
    │   ├── ports/             # Interfaces owned by the core
    │   └── errors/            # Domain error hierarchy
    └── adapters/
        ├── http/              # Driving adapter (FastAPI routes + handlers)
        ├── llm/ollama/        # Driven adapter (Ollama streaming client)
        └── storage/           # Driven adapters (Azure Blob Storage, local storage)
```

Dependencies point inward: `core` defines the port, the adapters implement or
consume it, and `starter.py` wires everything together.

## Requirements

- Python 3.11+
- [Ollama](https://ollama.com/) running locally
- A model available in Ollama (for example `llama3.1`)
- An Azure Storage account and a Blob container for uploaded documents

## Local setup

### 1. Clone the repository

```bash
git clone https://github.com/Edmartt/klaus-doc-eater.git
```

```
cd klaus-doc-eater/
```

### 2. Create and activate a virtual environment

Windows:

```bat
python -m venv env
env\Scripts\activate
```

macOS / Linux:

```bash
python -m venv env
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Install Ollama from <https://ollama.com/>, then:

```bash
ollama serve
ollama pull llama3.1
```

Check the available models with:

```bash
ollama list
```

### 5. Configure the environment

Create your local `.env` from the example:

```bash
cp .env.example .env
```

Windows CMD:

```bat
copy .env.example .env
```

| Variable                   | Description                                               | Example                                                                                          |
|----------------------------|-----------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| `LLM_ENDPOINT`             | Full Ollama generate endpoint (not the base URL)          | `http://localhost:11434/api/generate`                                                            |
| `LLM_MODEL`                | Model name as shown by `ollama list`                      | `llama3.1`                                                                                       |
| `SYSTEM_PROMPT`            | System instruction prepended to every request             | `You are a helpful assistant.`                                                                   |
| `AZURE_STORAGE_CONNECTION` | Azure Storage connection string. Keep it secret           | `DefaultEndpointsProtocol=https;AccountName=<account>;AccountKey=<key>;EndpointSuffix=core.windows.net` |
| `AZURE_CONTAINER_NAME`     | Blob container where uploaded PDFs are stored             | `documents`                                                                                      |
| `ASSETS_PATH`              | Optional. Directory used by the LocalStorage adapter only | `<project>/assets/documents`                                                                     |

### 6. Run the API

```bash
uvicorn run:app --reload
```

The API is available at <http://127.0.0.1:8000> and the interactive docs at
<http://127.0.0.1:8000/docs>.

## API

### `POST /api/v1/content`

Streams the model response as `text/plain` (chunked transfer).

Request body:

```json
{ "content": "string, minimum length 2" }
```

Example with `curl` (the `-N` flag disables buffering so you can see the stream
as it arrives):

```bash
curl -N -X POST "http://127.0.0.1:8000/api/v1/content" \
  -H "Content-Type: application/json" \
  -d '{"content": "Explain what this project does."}'
```

Windows CMD:

```bat
curl -N -X POST "http://127.0.0.1:8000/api/v1/content" ^
  -H "Content-Type: application/json" ^
  -d "{\"content\": \"Explain what this project does.\"}"
```

PowerShell (using a body file to avoid quoting issues):

```powershell
'{"content":"Explain what this project does."}' | Set-Content body.json
curl.exe -N -X POST "http://127.0.0.1:8000/api/v1/content" `
  -H "Content-Type: application/json" --data "@body.json"
```

Responses:

| Status | Meaning                                                       |
|--------|---------------------------------------------------------------|
| `200`  | Streamed model output                                         |
| `422`  | Invalid body (`content` missing or shorter than 2 characters) |
| `502`  | Ollama returned an error (for example, model not found)       |
| `503`  | Ollama is unreachable                                         |

Example of a validation error:

```bash
curl -i -X POST "http://127.0.0.1:8000/api/v1/content" \
  -H "Content-Type: application/json" \
  -d '{"content": "a"}'
```

### `POST /api/v1/documents`

Uploads a PDF document. The file is validated by extension, content type and
`%PDF-` signature, then stored in Azure Blob Storage under a UUID filename.

Multipart form field: `file`.

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/documents" \
  -F "file=@document.pdf;type=application/pdf"
```

Successful response (`201`):

```json
{ "response": { "file_id": "<uuid>.pdf" } }
```

Responses:

| Status | Meaning                                                  |
|--------|----------------------------------------------------------|
| `201`  | Document stored                                          |
| `400`  | Missing filename                                         |
| `415`  | File is not a valid or allowed PDF                       |
| `422`  | Multipart body without the `file` field                  |
| `500`  | The document could not be read or persisted              |

## Roadmap

- [x] Upload PDF files with validation and Azure Blob Storage.
- [ ] Enforce a maximum upload size.
- [ ] Extract text from PDFs.
- [ ] Chunk long documents.
- [ ] Answer questions grounded in document content.
- [ ] Add tests (unit tests for `ChatService`, integration tests for the HTTP adapter).
- [ ] Graceful shutdown with FastAPI `lifespan` (close the HTTP client).
- [ ] Persist and stream longer conversations.

## Disclaimer

This is an experimental, self-taught learning project. It is not production-ready
and should not be treated as a reference implementation of PDF processing or LLM
systems.
