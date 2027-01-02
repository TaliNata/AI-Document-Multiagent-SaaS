from typing import Annotated
import uuid

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.dependencies import CurrentUser
from app.models import Document
from app.schemas.document import DocumentResponse
from app.services.document_storage import save_document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    file: UploadFile = File(...),
):
    storage_path, file_size = await save_document(file)

    document = Document(
        organization_id=current_user.organization_id,
        uploaded_by=current_user.id,
        filename=file.filename or "unnamed",
        storage_path=storage_path,
        content_type=file.content_type or "application/octet-stream",
        file_size=file_size,
    )

    db.add(document)
    await db.flush()
    await db.refresh(document)
    await db.commit()

    return document


@router.get("/", response_model=list[DocumentResponse])
async def get_documents(
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    result = await db.execute(
        select(Document).where(Document.organization_id == current_user.organization_id)
    )
    return result.scalars().all()


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    result = await db.execute(
        select(Document).where(
            Document.id == document_id,
            Document.organization_id == current_user.organization_id,
        )
    )

    document = result.scalar_one_or_none()

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return document
