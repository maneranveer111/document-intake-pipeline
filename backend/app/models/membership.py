from sqlalchemy import ForeignKey, String, UniqueConstraint
from  sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class Membership(Base):
    __tablename__ = "memberships"

    __table_args__ = (
        UniqueConstraint("user_id", "workspace_id", name="uq_membership_user_workspace"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    workspace_id: Mapped[int] = mapped_column(
        ForeignKey("workspaces.id", ondelete="CASCADE"), index=True
    )

    role: Mapped[str] = mapped_column(String(20))