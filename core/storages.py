import mimetypes
from typing import TYPE_CHECKING, Literal

import requests
from django.conf import settings
from django.core.files.storage import Storage
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.utils.deconstruct import deconstructible

if TYPE_CHECKING:
    from requests import Response


@deconstructible
class VercelBlobStorage(Storage):
    def __init__(self, token=None, blob_url=None) -> None:
        self.token: str = token or settings.BLOB_READ_WRITE_TOKEN
        self.blob_url: str = blob_url or settings.VERCEL_BLOB_URL + '/'

    def _save(self, name: str, content: InMemoryUploadedFile) -> str | None:
        file_bytes: bytes = content.read()
        print(name, type(file_bytes), )

        headers: dict[str, str] = {
            "access": "public",
            "authorization": f'Bearer {self.token}',
            "x-content-type": mimetypes.guess_type(url=name, strict=False)[0],
            "x-content-length": str(len(file_bytes))
        }
        print(headers)
        response: "Response" = requests.put(url=self.blob_url + name, headers=headers, data=file_bytes).json()

        if response.status_code == 200:
            return response.json()["url"]
        else:
            error_message: dict[str, str] = response.json()
            raise IOError(f"Failed to upload file: {error_message}")

    def url(self, name: str) -> str:
        return name

    def exists(self, name: str) -> Literal[False]:
        return False
