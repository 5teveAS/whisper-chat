"""
Conversation deletion audit logging functions.
Provides specific audit logging for conversation deletion actions.
"""

from typing import Optional, Dict, Any

class ConversationDeletionAudit:
    """Conversation deletion specific audit logging methods."""
    
    def __init__(self, audit_service):
        self.audit_service = audit_service
    
    async def log_conversation_deleted(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        customer_name: Optional[str] = None,
        department_id: Optional[str] = None,
        conversation_summary: Optional[Dict[str, Any]] = None,
        deletion_reason: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """
        Log conversation deletion event.
        
        Args:
            actor_id: ID of the user performing the deletion
            actor_name: Name of the user performing the deletion
            conversation_id: ID of the deleted conversation
            customer_phone: Phone number of the customer
            customer_name: Name of the customer (if available)
            department_id: Department ID where conversation was located
            conversation_summary: Summary of conversation data before deletion
            deletion_reason: Reason provided for deletion
            correlation_id: Request correlation ID for tracing
            
        Returns:
            str: The ID of the created audit log entry, None if failed
        """
        payload = {
            "conversation_id": conversation_id,
            "customer_phone": customer_phone,
            "deletion_reason": deletion_reason or "No reason provided",
        }
        
        if customer_name:
            payload["customer_name"] = customer_name
            
        if conversation_summary:
            payload["conversation_summary"] = conversation_summary
            
        return await self.audit_service.log_event(
            action="conversation_deleted",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload=payload,
            correlation_id=correlation_id,
        )
    
    async def log_conversation_deletion_attempted(
        self,
        actor_id: str,
        actor_name: str,
        conversation_id: str,
        customer_phone: str,
        department_id: Optional[str] = None,
        failure_reason: Optional[str] = None,
        correlation_id: Optional[str] = None,
    ) -> Optional[str]:
        """
        Log failed conversation deletion attempt.
        
        Args:
            actor_id: ID of the user attempting the deletion
            actor_name: Name of the user attempting the deletion
            conversation_id: ID of the conversation that couldn't be deleted
            customer_phone: Phone number of the customer
            department_id: Department ID where conversation was located
            failure_reason: Reason why deletion failed
            correlation_id: Request correlation ID for tracing
            
        Returns:
            str: The ID of the created audit log entry, None if failed
        """
        return await self.audit_service.log_event(
            action="conversation_deletion_attempted",
            actor_id=actor_id,
            actor_name=actor_name,
            customer_phone=customer_phone,
            conversation_id=conversation_id,
            department_id=department_id,
            payload={
                "failure_reason": failure_reason or "Unknown error",
                "timestamp": self.audit_service._get_current_timestamp()
            },
            correlation_id=correlation_id,
        )

