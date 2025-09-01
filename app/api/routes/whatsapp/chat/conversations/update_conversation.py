from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, status

from app.config.error_codes import ErrorCode
from app.core.logger import logger
from app.core.middleware import get_correlation_id
from app.db.client import database
from app.db.models.auth import User
from app.schemas.whatsapp.chat import ConversationResponse, ConversationUpdate
from app.services import audit_service
from app.services.auth import require_permissions

router = APIRouter()

@router.put("/{conversation_id}", response_model=ConversationResponse)
async def update_conversation(
    conversation_id: str,
    conversation_update: ConversationUpdate,
    current_user: User = Depends(require_permissions(["conversations:update"])),
):
    """
    Update conversation by ID.
    Requires 'conversations:update' permission.
    """
    db = database.db

    try:
        conversation_obj_id = ObjectId(conversation_id)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorCode.INVALID_CONVERSATION_ID
        )

    # Prepare update data
    update_data = conversation_update.model_dump(exclude_unset=True)
    if update_data:
        update_data["updated_at"] = datetime.now(timezone.utc)
        update_data["updated_by"] = current_user.id

        result = await db.conversations.update_one(
            {"_id": conversation_obj_id}, {"$set": update_data}
        )

        if result.matched_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail=ErrorCode.CONVERSATION_NOT_FOUND
            )

        # Get conversation for audit logging
        conversation = await db.conversations.find_one({"_id": conversation_obj_id})

        # Log priority change if it changed
        if priority_changed:
            await audit_service.conversations.log_priority_changed(
                actor_id=str(current_user.id),
                actor_name=current_user.name or current_user.email,
                conversation_id=conversation_id,
                customer_phone=conversation.get("customer_phone"),
                department_id=str(conversation.get("department_id")) if conversation.get("department_id") else None,
                from_priority=conversation.get("priority"),
                to_priority=update_data.priority,
                correlation_id=correlation_id
            )

        # Log agent transfer if it changed
        if agent_transferred:
            await audit_service.conversations.log_agent_transfer(
                actor_id=str(current_user.id),
                actor_name=current_user.name or current_user.email,
                conversation_id=conversation_id,
                customer_phone=conversation.get("customer_phone"),
                from_department_id=str(conversation.get("department_id")) if conversation.get("department_id") else None,
                to_department_id=str(update_data.department_id) if update_data.department_id else None,
                from_agent_id=str(conversation.get("assigned_agent_id")) if conversation.get("assigned_agent_id") else None,
                to_agent_id=str(update_data.assigned_agent_id) if update_data.assigned_agent_id else None,
                reason="Manual update",
                correlation_id=correlation_id
            )

    # Return updated conversation
    updated_conversation = await db.conversations.find_one({"_id": conversation_obj_id})
    return ConversationResponse(**updated_conversation)
