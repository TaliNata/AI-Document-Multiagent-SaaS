from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile


STORAGE_DIR = Path("uploads")


async def save_document(file: UploadFile) -> tuple[str, int]:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    file_extension = Path(file.filename or "").suffix
    stored_filename = f"{uuid4()}{file_extension}"

    file_path = STORAGE_DIR / stored_filename

    file_size = 0

    with file_path.open("wb") as buffer:
        while chunk := await file.read(1024 * 1024):
            buffer.write(chunk)
            file_size += len(chunk)

    return str(file_path), file_size