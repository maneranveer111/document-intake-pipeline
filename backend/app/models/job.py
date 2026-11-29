from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.constants import JobStatus
from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    __table_args__ = (
        UniqueConstraint("workspace_id", "file_hash", name="uq_job_workspace_file_hash"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    workspace_id: Mapped[int] = mapped_column(
        ForeignKey("workspaces.id", ondelete="CASCADE"), index=True
    )

    uploaded_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), index=True
    )

    document_type_id: Mapped[int] = mapped_column(
        ForeignKey("document_types.id", ondelete="RESTRICT")
    )

    original_filename: Mapped[str] = mapped_column(String(255))

    stored_path: Mapped[str] = mapped_column(String(500))

    file_hash: Mapped[str] = mapped_column(String(64))

    mime_type: Mapped[str] = mapped_column(String(50))

    size_bytes: Mapped[int] = mapped_column()

    status: Mapped[str] = mapped_column(
        String(30),
        default=JobStatus.QUEUED.value,
        server_default=JobStatus.QUEUED.value,
    )

    error: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )