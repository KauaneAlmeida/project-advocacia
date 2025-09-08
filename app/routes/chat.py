"""
Chat Routes

Contains all chat-related API endpoints including the main /chat endpoint
for processing user messages and returning AI responses.
"""

from fastapi import APIRouter, HTTPException, status
from app.models.request import ChatRequest
from app.models.response import ChatResponse
from app.services.ai_service import process_chat_message
import logging

# Configure logging
logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Process chat messages and return AI responses.
    
    Args:
        request (ChatRequest): The chat request containing the user message
        
    Returns:
        ChatResponse: The AI response to the user message
        
    Raises:
        HTTPException: If there's an error processing the request
    """
    try:
        # Log the incoming request
        logger.info(f"Received chat message: {request.message}")
        
        # Validate message content
        if not request.message.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message cannot be empty"
            )
        
        # Process the message through AI service
        ai_reply = await process_chat_message(request.message)
        
        # Create and return response
        response = ChatResponse(reply=ai_reply)
        logger.info(f"Sending reply: {response.reply}")
        
        return response
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log and handle unexpected errors
        logger.error(f"Error processing chat message: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process chat message"
        )

@router.get("/chat/status")
async def chat_status():
    """
    Get the status of the chat service.
    
    Returns:
        dict: Status information about the chat service
    """
    return {
        "service": "chat",
        "status": "active",
        "message": "Chat service is running and ready to process messages"
    }