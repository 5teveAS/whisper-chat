"""
Tag actions audit logging functions.
Provides specific audit logging for tag-related actions.
"""

from typing import Optional, Dict, Any

class TagAudit:
    """Tag-specific audit logging methods."""
    
    def __init__(self, audit_service):
        self.audit_service = audit_service
    
    async def log_tag_added(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        tag_name: Optional[str] = None,
        tag_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log tag added event."""
        return await self.audit_service.log_event(
            action="tag_added",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={"tag_name": tag_name, "tag_id": tag_id},
            correlation_id=correlation_id,
        )

    async def log_tag_created(
        self,
        actor_id: str,
        actor_name: str,
        tag_id: str,
        tag_name: str,
        tag_category: str,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log tag creation event."""
        return await self.audit_service.log_event(
            action="tag_created",
            actor_id=actor_id,
            actor_name=actor_name,
            payload={
                "tag_id": tag_id,
                "tag_name": tag_name,
                "tag_category": tag_category
            },
            correlation_id=correlation_id,
        )

    async def log_tag_updated(
        self,
        actor_id: str,
        actor_name: str,
        tag_id: str,
        tag_name: str,
        changes: Dict[str, Any],
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log tag update event."""
        return await self.audit_service.log_event(
            action="tag_updated",
            actor_id=actor_id,
            actor_name=actor_name,
            payload={
                "tag_id": tag_id,
                "tag_name": tag_name,
                "changes": changes
            },
            correlation_id=correlation_id,
        )

    async def log_tag_deleted(
        self,
        actor_id: str,
        actor_name: str,
        tag_id: str,
        tag_name: str,
        tag_category: str,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log tag deletion event."""
        return await self.audit_service.log_event(
            action="tag_deleted",
            actor_id=actor_id,
            actor_name=actor_name,
            payload={
                "tag_id": tag_id,
                "tag_name": tag_name,
                "tag_category": tag_category
            },
            correlation_id=correlation_id,
        )

    async def log_conversation_tag_added(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        tag_id: str,
        tag_name: str,
        auto_assigned: bool = False,
        confidence_score: Optional[float] = None,
        department_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log conversation tag assignment event."""
        payload = {
            "tag_id": tag_id,
            "tag_name": tag_name,
            "auto_assigned": auto_assigned
        }
        if confidence_score is not None:
            payload["confidence_score"] = confidence_score
            
        return await self.audit_service.log_event(
            action="conversation_tag_added",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload=payload,
            correlation_id=correlation_id,
        )

    async def log_conversation_tag_removed(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        tag_id: str,
        tag_name: str,
        department_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """Log conversation tag removal event."""
        return await self.audit_service.log_event(
            action="conversation_tag_removed",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={
                "tag_id": tag_id,
                "tag_name": tag_name
            },
            correlation_id=correlation_id,
        )

