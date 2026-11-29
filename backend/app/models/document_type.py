from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class DocumentType(Base):
    __tablename__ = "document_types"

    __table_args__ = (
        UniqueConstraint("workspace_id", "slug", name="uq_document_type_workspace_slug"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    workspace_id: Mapped[int] = mapped_column(
        ForeignKey("workspaces.id", ondelete="CASCADE"), index=True
    )

    name: Mapped[str] = mapped_column(String(100))

    slug: Mapped[str] = mapped_column(String(100))