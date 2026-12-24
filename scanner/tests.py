from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from PIL import Image


class ScannerViewTests(TestCase):
    def test_index_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Chest X-ray analysis")

    def test_invalid_upload_shows_error(self):
        upload = SimpleUploadedFile(
            "notes.txt", b"not an image", content_type="text/plain"
        )
        response = self.client.post("/", {"image": upload})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please choose a valid")

    def test_empty_model_shows_explicit_error(self):
        buffer = BytesIO()
        Image.new("RGB", (10, 10), "white").save(buffer, format="PNG")
        upload = SimpleUploadedFile(
            "xray.png", buffer.getvalue(), content_type="image/png"
        )
        response = self.client.post("/", {"image": upload})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "model file is missing or empty")
