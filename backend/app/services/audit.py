from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


def log_action(
    db: Session,
    workspace_id: int,
    user_id: int | None,
    action: str,
    target_type: str | None = None,
    target_id: int | None = None,
) -> AuditLog:
    entry = AuditLog(
        workspace_id=workspace_id,
        user_id=user_id,
        action=action,
        target_type=target_type,
        target_id=target_id,
    )
    db.add(entry)
    return entry