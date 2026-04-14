# 🗒️ FastAPI — Notes API

A simple in-memory **Notes REST API** built with FastAPI. Supports full CRUD operations — create, read, update, and delete notes.

---

## 🚀 Features

- Full CRUD API built with [FastAPI](https://fastapi.tiangolo.com/)
- In-memory note storage with auto-incrementing IDs
- Request/response validation via [Pydantic](https://docs.pydantic.dev/)
- Dependency management via [`uv`](https://docs.astral.sh/uv/) — fast, modern Python package manager
- Auto-generated interactive API docs (Swagger UI & ReDoc) out of the box

---

## 📁 Project Structure

```
FastAPI---Hello-World/
├── main.py            # FastAPI application entry point
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
├── .python-version    # Pinned Python version
└── .gitignore
```

---

## 🛠️ Prerequisites

- [Python](https://www.python.org/) (version pinned in `.python-version`)
- [`uv`](https://docs.astral.sh/uv/) — install via:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## 📦 Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/nsfwsabir/FastAPI---Hello-World.git
cd FastAPI---Hello-World
uv sync
```

---

## ▶️ Running the Server

```bash
uv run fastapi dev main.py
```

The server starts at **`http://127.0.0.1:8000`** by default.

---

## 🌐 API Endpoints

| Method   | Endpoint           | Description              |
|----------|--------------------|--------------------------|
| `POST`   | `/notes`           | Create a new note        |
| `GET`    | `/notes`           | Retrieve all notes       |
| `GET`    | `/notes/{note_id}` | Retrieve a note by ID    |
| `PUT`    | `/notes/{note_id}` | Update a note by ID      |
| `DELETE` | `/notes/{note_id}` | Delete a note by ID      |

### Request Body (POST / PUT)

```json
{
  "title": "My Note",
  "description": "This is the note content."
}
```

### Example Response

```json
{
  "id": 0,
  "title": "My Note",
  "description": "This is the note content."
}
```

### Error Responses

| Status | Description              |
|--------|--------------------------|
| `404`  | Note not found           |

---

## 📖 Interactive Docs

FastAPI automatically generates documentation — no setup needed:

| Type       | URL                             |
|------------|---------------------------------|
| Swagger UI | http://127.0.0.1:8000/docs      |
| ReDoc      | http://127.0.0.1:8000/redoc     |

---

## 🧰 Tech Stack

| Tool      | Purpose                        |
|-----------|--------------------------------|
| FastAPI   | Web framework + dev server     |
| Pydantic  | Data validation & serialization|
| uv        | Package & environment manager  |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
