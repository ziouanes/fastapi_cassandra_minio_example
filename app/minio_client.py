from minio import Minio

class MinioClient:
    def __init__(self):
        self.client = Minio(
            'minio:9001',
            access_key='minioadmin',
            secret_key='minioadmin',
            secure=False
        )
        self.bucket = 'course-files'
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    def upload_file(self, course_id, filename, file_data):
        object_name = f"{course_id}/{filename}"
        self.client.put_object(
            self.bucket, object_name, file_data, length=-1, part_size=10*1024*1024
        )

    def get_file_url(self, course_id, filename):
        object_name = f"{course_id}/{filename}"
        return self.client.presigned_get_object(self.bucket, object_name)
