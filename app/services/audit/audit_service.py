"""
Domain-level audit logging service for WhatsApp Business Platform.
Provides comprehensive audit logging for all business activities.
"""

from datetime import datetime, timezone
from typing import Any, Dict, Optional

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection

from app.core.config import settings
from app.core.logger import logger
from app.services.base_service import BaseService


class AuditService(BaseService):
    """
    Service for domain-level audit logging.

    Tracks all business activities in WhatsApp conversations including:
    - Message sending/receiving
    - Agent transfers
    - Conversation status changes
    - Tag and note management
    - Priority changes
    - User management actions
    """

    def __init__(self):
        super().__init__()
        # Import here to avoid circular import
        from app.services.audit.user_management import UserManagementAudit
        from app.services.audit.conversations import ConversationAudit
        from app.services.audit.messages import MessageAudit
        from app.services.audit.tags import TagAudit
        from app.services.audit.deletions import ConversationDeletionAudit
        
        self.user_management = UserManagementAudit(self)
        self.conversations = ConversationAudit(self)
        self.messages = MessageAudit(self)
        self.tags = TagAudit(self)
        self.deletions = ConversationDeletionAudit(self)

    def _get_current_timestamp(self) -> str:
        """Get current timestamp in ISO format."""
        return datetime.now(timezone.utc).isoformat()

    async def log_event(
        self,
        action: str,
        actor_id: Optional[str] = None,
        actor_name: Optional[str] = None,
        customer_phone: Optional[str] = None,
        conversation_id: Optional[str] = None,
        department_id: Optional[str] = None,
        payload: Optional[Dict[str, Any]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """
        Log an audit event with domain-specific schema.

        Args:
            action: The action performed (e.g., message_sent, agent_transfer)
            actor_id: ID of the user/system performing the action
            actor_name: Name of the user/system performing the action
            customer_phone: Phone number of the customer involved
            conversation_id: ID of the conversation involved
            department_id: ID of the department involved
            payload: Additional action-specific data
            metadata: Additional context and correlation data
            correlation_id: Request correlation ID for tracing

        Returns:
            str: The ID of the created audit log entry, None if failed
        """
        try:
            db = await self._get_db()
            
            # Prepare metadata with correlation ID
            audit_metadata = metadata or {}
            if correlation_id:
                audit_metadata["correlation_id"] = correlation_id

            # Create audit log document
            audit_doc = {
                "conversation_id": ObjectId(conversation_id) if conversation_id else None,
                "customer_phone": customer_phone,
                "actor_id": ObjectId(actor_id) if actor_id else None,
                "actor_name": actor_name,
                "department_id": ObjectId(department_id) if department_id else None,
                "action": action,
                "payload": payload or {},
                "created_at": datetime.now(timezone.utc),
                "metadata": audit_metadata,
            }

            # Insert audit document
            collection: AsyncIOMotorCollection = db.audit_logs
            result = await collection.insert_one(audit_doc)

            # Log successful audit entry
            logger.info(
                f"Audit event logged: {action}",
                extra={
                    "audit_id": str(result.inserted_id),
                    "action": action,
                    "actor_id": actor_id,
                    "conversation_id": conversation_id,
                    "correlation_id": correlation_id,
                },
            )

            return str(result.inserted_id)

        except Exception as e:
            logger.error(
                f"Failed to log audit event: {action}",
                extra={
                    "error": str(e),
                    "action": action,
                    "actor_id": actor_id,
                    "conversation_id": conversation_id,
                    "correlation_id": correlation_id,
                },
                exc_info=True,
            )
            return None


# Global audit service instance
audit_service = AuditService()
