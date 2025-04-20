# FastAPI + Cassandra + MinIO Example

This project demonstrates a simple file upload and download system using **FastAPI**, **Cassandra**, and **MinIO**, with a web UI.

---

## Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop) and Docker Compose installed (Windows, macOS, or Linux).
- Python 3.11 installed (only needed if you plan to run locally outside Docker).
- Git (or download as ZIP).

---

## Project Structure

```
docker-compose.yml
Dockerfile
app/
├── __init__.py
├── cassandra_client.py
├── main.py
├── minio_client.py
├── requirements.txt
└── static/
    └── upload.html
```

---

## Step-by-Step Setup Guide (Prioritized)

### 🔹 1. Clone or Download the Repository

```bash
git clone <repo-url>
cd <repo-directory>
```

Or download the ZIP and extract it, then navigate into the project folder.

---

### 🔹 2. Verify File Structure

Ensure the following:

- `upload.html` is in `app/static/`
- `requirements.txt` is in `app/`
- The `Dockerfile` references the correct working directory (`WORKDIR /app`)
- FastAPI is properly serving static files in `main.py`

---

### 🔹 3. Build and Start with Docker

From the project root (where `docker-compose.yml` is located), run:

```bash
docker-compose up --build
```

This will:

- Build the FastAPI app container.
- Start Cassandra and MinIO services.
- Map services to:
  - FastAPI: [http://localhost:8000](http://localhost:8000)
  - MinIO: [http://localhost:9000](http://localhost:9000)  
    (Login: `minioadmin` / `minioadmin`)

---

### 🔹 4. Access the Web UI

Open your browser and navigate to:

```
http://localhost:8000/static/upload.html
```

- To upload a file:  
  Enter a **Course ID**, choose a file, and click **Upload**.
- To download a file:  
  Enter **Course ID** and **filename**, then click **Get Download Link**.

---

### 🔹 5. View API Documentation (Swagger UI)

FastAPI provides an interactive API UI at:

```
http://localhost:8000/docs
```

---

## File Storage in MinIO

Uploaded files are organized inside the `course-files` bucket by course ID:

```
course-files/
├── math101/
│   └── file1.pdf
├── phy202/
│   └── chapter1.pdf
```

---

## Troubleshooting

### 🔸 404 on `/static/upload.html`

- Ensure `upload.html` exists at `app/static/upload.html`.
- The `static` directory must be properly mounted or served in `main.py`.

### 🔸 `ModuleNotFoundError`

- Make sure dependencies in `requirements.txt` are correctly listed.
- The Docker build should install them automatically using:

  ```Dockerfile
  RUN pip install -r requirements.txt
  ```

### 🔸 Port Already in Use

- Change port mappings in `docker-compose.yml`, for example:

  ```yaml
  ports:
    - "8001:8000"
    - "9001:9000"
  ```

---

## Stopping the Project

To stop all services:

1. Press `Ctrl+C` in the terminal.
2. Then run:

   ```bash
   docker-compose down
   ```

---

## License

MIT
