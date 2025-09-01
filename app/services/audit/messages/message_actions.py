"""
Message actions audit logging functions.
Provides specific audit logging for message-related actions.
"""

from typing import Optional, Dict, Any

class MessageAudit:
    """Message-specific audit logging methods."""
    
    def __init__(self, audit_service):
        self.audit_service = audit_service
    
    async def log_message_sent(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        message_type: str = "text",
        message_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log message sent event."""
        return await self.audit_service.log_event(
            action="message_sent",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"message_type": message_type, "message_id": message_id},
            correlation_id=correlation_id,
        )

    async def log_note_added(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        note_id: Optional[str] = None,
        note_type: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log note added event."""
        return await self.audit_service.log_event(
            action="note_added",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"note_id": note_id, "note_type": note_type},
            correlation_id=correlation_id,
        )

