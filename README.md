# FastAPI + Cassandra + MinIO File Storage

A simple course file storage service. Files are uploaded through a FastAPI application, stored as objects in MinIO, and their metadata (course ID and file name) is recorded in Cassandra. A small web page lets you upload files and generate download links.

## Features

- Web UI (`upload.html`) with two forms: upload a file for a course, and get a download link for a file
- File upload endpoint that stores the object in MinIO under `course-files/<course_id>/<filename>`
- Metadata stored in Cassandra (keyspace `course_files`, table `files` keyed by `course_id` and `filename`), created automatically on startup
- Download link endpoint that checks Cassandra first, then returns a presigned MinIO URL (404 if the file is unknown)
- MinIO bucket `course-files` created automatically if it does not exist
- Docker Compose setup that runs the API, Cassandra and MinIO together
- Interactive API documentation through FastAPI's Swagger UI

## Tech Stack

- Python 3.11
- FastAPI, Uvicorn and python-multipart
- Apache Cassandra 4.1 (`cassandra-driver`)
- MinIO (`minio` Python client)
- Docker and Docker Compose

## Project Structure

```
.
├── docker-compose.yml        # FastAPI, Cassandra and MinIO services
├── Dockerfile                # FastAPI image (python:3.11-slim)
├── FastAPI_Project_Guide_Prioritized.md   # Detailed setup and troubleshooting guide
└── app/
    ├── main.py               # FastAPI routes
    ├── cassandra_client.py   # Cassandra connection, keyspace and table creation
    ├── minio_client.py       # MinIO bucket handling, uploads and presigned URLs
    ├── requirements.txt
    └── static/
        ├── upload.html       # Upload and download-link forms
        └── styles.css
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11 (only if you want to run the app outside Docker)

### Run with Docker Compose

From the project root:

```bash
docker-compose up --build
```

This builds the FastAPI image and starts the three services:

| Service   | Port(s)      | Description                     |
| --------- | ------------ | ------------------------------- |
| FastAPI   | 8000         | API and web UI                  |
| Cassandra | 9042         | Metadata database               |
| MinIO     | 9000, 9001   | Object storage API and web console |

MinIO's root user and password are set in `docker-compose.yml` (`MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD`) and must match the access and secret keys used in `app/minio_client.py`. Change them for anything other than local testing.

Cassandra can take some time to accept connections on first start. If the API container exits because it cannot connect, start it again once Cassandra is ready.

To stop everything:

```bash
docker-compose down
```

## Usage

### Web UI

Open http://localhost:8000/static/upload.html:

- **Upload File**: enter a course ID, choose a file and click **Upload**.
- **Get Download Link**: enter the course ID and the file name, then click **Get Download Link** to receive a link to the file.

Uploaded files are organized by course inside the `course-files` bucket:

```
course-files/
├── math101/
│   └── file1.pdf
└── phy202/
    └── chapter1.pdf
```

### API

| Method | Endpoint          | Parameters                                   | Description |
| ------ | ----------------- | -------------------------------------------- | ----------- |
| GET    | `/`               |                                              | Returns the upload page |
| POST   | `/upload`         | Form data: `course_id`, `file`               | Uploads the file to MinIO and saves its metadata in Cassandra |
| GET    | `/download-link`  | Query: `course_id`, `filename`               | Returns an HTML link with a presigned download URL, or 404 |

Swagger UI is available at http://localhost:8000/docs.

## Troubleshooting

- **404 on `/static/upload.html`**: make sure `upload.html` exists in `app/static/`.
- **`ModuleNotFoundError`**: check `app/requirements.txt`; the Docker build installs it with `pip install -r requirements.txt`.
- **Port already in use**: change the host side of the port mappings in `docker-compose.yml` (for example `"8001:8000"`).

See `FastAPI_Project_Guide_Prioritized.md` for the full step-by-step guide.
