"""Delete conversation endpoint."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.config.error_codes import ErrorCode
from app.core.logger import logger
from app.core.middleware import get_correlation_id
from app.services.auth import require_permissions, check_user_permission
from app.db.models.auth import User
from app.schemas.whatsapp.chat.conversation import ConversationResponse
from app.services import conversation_service, message_service, audit_service
from app.core.error_handling import handle_database_error

router = APIRouter()

@router.delete("/{conversation_id}", response_model=ConversationResponse)
async def delete_conversation(
    conversation_id: str,
    current_user: User = Depends(require_permissions(["conversations:delete"]))
):
    """
    Delete a conversation and all its messages.
    
    Args:
        conversation_id: ID of the conversation to delete
        current_user: Current authenticated user
        
    Returns:
        Deleted conversation details
    """
    correlation_id = get_correlation_id()
    
    try:
        # Get conversation to verify access and collect data for audit
        conversation = await conversation_service.get_conversation(conversation_id)
        if not conversation:
            # Log failed deletion attempt
            await audit_service.deletions.log_conversation_deletion_attempted(
                actor_id=str(current_user.id),
                actor_name=current_user.name or current_user.email,
                conversation_id=conversation_id,
                customer_phone="unknown",
                failure_reason="Conversation not found",
                correlation_id=correlation_id
            )
            
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=ErrorCode.CONVERSATION_NOT_FOUND
            )
        
        # Check permissions
        if not current_user.is_super_admin:
            if (conversation.get("assigned_agent_id") != current_user.id and 
                not await check_user_permission(current_user.id, "conversations:delete_all")):
                
                # Log failed deletion attempt due to permissions
                await audit_service.deletions.log_conversation_deletion_attempted(
                    actor_id=str(current_user.id),
                    actor_name=current_user.name or current_user.email,
                    conversation_id=conversation_id,
                    customer_phone=conversation.get("customer_phone", "unknown"),
                    department_id=str(conversation.get("department_id")) if conversation.get("department_id") else None,
                    failure_reason="Insufficient permissions",
                    correlation_id=correlation_id
                )
                
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=ErrorCode.PERMISSION_DENIED
                )
        
        # Prepare conversation summary for audit before deletion
        conversation_summary = {
            "customer_phone": conversation.get("customer_phone"),
            "customer_name": conversation.get("customer_name"),
            "status": conversation.get("status"),
            "priority": conversation.get("priority"),
            "assigned_agent_id": str(conversation.get("assigned_agent_id")) if conversation.get("assigned_agent_id") else None,
            "department_id": str(conversation.get("department_id")) if conversation.get("department_id") else None,
            "message_count": conversation.get("message_count", 0),
            "created_at": conversation.get("created_at"),
            "updated_at": conversation.get("updated_at"),
        }
        
        # Delete conversation using service
        deleted_conversation = await conversation_service.delete_conversation(conversation_id)
        
        if not deleted_conversation:
            # Log failed deletion attempt
            await audit_service.deletions.log_conversation_deletion_attempted(
                actor_id=str(current_user.id),
                actor_name=current_user.name or current_user.email,
                conversation_id=conversation_id,
                customer_phone=conversation.get("customer_phone", "unknown"),
                department_id=str(conversation.get("department_id")) if conversation.get("department_id") else None,
                failure_reason="Service deletion failed",
                correlation_id=correlation_id
            )
            
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=ErrorCode.CONVERSATION_NOT_FOUND
            )
        
        # Log successful deletion
        await audit_service.deletions.log_conversation_deleted(
            actor_id=str(current_user.id),
            actor_name=current_user.name or current_user.email,
            conversation_id=conversation_id,
            customer_phone=conversation.get("customer_phone", "unknown"),
            customer_name=conversation.get("customer_name"),
            department_id=str(conversation.get("department_id")) if conversation.get("department_id") else None,
            conversation_summary=conversation_summary,
            deletion_reason="User initiated deletion",
            correlation_id=correlation_id
        )
        
        logger.info(f"✅ [DELETE_CONVERSATION] Deleted conversation {conversation_id} by user {current_user.email}")
        
        return ConversationResponse(**deleted_conversation)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ [DELETE_CONVERSATION] Error deleting conversation {conversation_id}: {str(e)}")
        
        # Log failed deletion attempt due to exception
        try:
            await audit_service.deletions.log_conversation_deletion_attempted(
                actor_id=str(current_user.id),
                actor_name=current_user.name or current_user.email,
                conversation_id=conversation_id,
                customer_phone="unknown",
                failure_reason=f"Exception: {str(e)}",
                correlation_id=correlation_id
            )
        except Exception as audit_error:
            logger.error(f"❌ [DELETE_CONVERSATION] Failed to log audit event: {str(audit_error)}")
        
        raise handle_database_error(e, "delete_conversation", "conversation") 