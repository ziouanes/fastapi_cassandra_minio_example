from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from cassandra_client import CassandraClient
from minio_client import MinioClient
import shutil
import os

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

cassandra_client = CassandraClient()
cassandra_client.create_keyspace_and_table()
minio_client = MinioClient()

@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("static/upload.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/upload")
def upload_file(course_id: str = Form(...), file: UploadFile = File(...)):
    # Save file temporarily
    temp_path = f"/tmp/{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    # Upload to MinIO
    with open(temp_path, "rb") as data:
        minio_client.upload_file(course_id, file.filename, data)
    # Save metadata to Cassandra
    cassandra_client.session.execute(
        "INSERT INTO files (course_id, filename) VALUES (%s, %s)",
        (course_id, file.filename)
    )
    os.remove(temp_path)
    return "File uploaded successfully."

@app.get("/download-link")
def get_download_link(course_id: str, filename: str):
    # Check if file exists in Cassandra
    result = cassandra_client.session.execute(
        "SELECT * FROM files WHERE course_id=%s AND filename=%s",
        (course_id, filename)
    )
    if not result.one():
        return HTMLResponse("File not found.", status_code=404)
    url = minio_client.get_file_url(course_id, filename)
    return f'<a href="{url}">Download {filename}</a>'
