from app.models.audit import AuditLog


def log(
    db,
    user_id,
    action,
    entity=None,
    entity_id=None,
    details=None
):
    audit = AuditLog(
        user_id=user_id,
        action=action,
        entity_type=entity,
        entity_id=entity_id,
        description=details
    )

    db.add(audit)