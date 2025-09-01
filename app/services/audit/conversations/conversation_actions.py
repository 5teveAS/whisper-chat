"""
Conversation actions audit logging functions.
Provides specific audit logging for conversation-related actions.
"""

from datetime import datetime, timezone
from typing import Optional, Dict, Any

class ConversationAudit:
    """Conversation-specific audit logging methods."""
    
    def __init__(self, audit_service):
        self.audit_service = audit_service
    
    async def log_conversation_created(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        customer_name: Optional[str] = None,
        department_id: Optional[str] = None,
        template_used: Optional[str] = None,
        message_sent: bool = False,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log conversation creation event."""
        return await self.audit_service.log_event(
            action="conversation_created",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={
                "customer_name": customer_name,
                "template_used": template_used,
                "message_sent": message_sent,
                "initiated_by": "agent"
            },
            correlation_id=correlation_id,
        )

    async def log_conversation_accessed(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: Optional[str] = None,
        messages_loaded: Optional[int] = None,
        access_method: str = "view",
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log conversation access event for performance tracking and security."""
        return await self.audit_service.log_event(
            action="conversation_accessed",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            payload={
                "access_method": access_method,
                "messages_loaded": messages_loaded,
                "timestamp": datetime.now(timezone.utc).isoformat()
            },
            correlation_id=correlation_id,
        )

    async def log_conversation_closed(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        reason: Optional[str] = None,
        resolution: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log conversation closed event."""
        return await self.audit_service.log_event(
            action="conversation_closed",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"reason": reason, "resolution": resolution},
            correlation_id=correlation_id,
        )

    async def log_agent_transfer(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        from_department_id: Optional[str] = None,
        to_department_id: Optional[str] = None,
        from_agent_id: Optional[str] = None,
        to_agent_id: Optional[str] = None,
        reason: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log agent transfer event."""
        return await self.audit_service.log_event(
            action="agent_transfer",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=to_department_id,
            payload={
                "from_department_id": from_department_id,
                "to_department_id": to_department_id,
                "from_agent_id": from_agent_id,
                "to_agent_id": to_agent_id,
                "reason": reason,
            },
            correlation_id=correlation_id,
        )

    async def log_status_changed(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        from_status: Optional[str] = None,
        to_status: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log status change event."""
        return await self.audit_service.log_event(
            action="status_changed",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"from_status": from_status, "to_status": to_status},
            correlation_id=correlation_id,
        )

    async def log_priority_changed(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        from_priority: Optional[str] = None,
        to_priority: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log priority change event."""
        return await self.audit_service.log_event(
            action="priority_changed",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"from_priority": from_priority, "to_priority": to_priority},
            correlation_id=correlation_id,
        )

