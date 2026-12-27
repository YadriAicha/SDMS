import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.chatbot.schema import (
    ChatbotRequest,
    ChatbotResponse
)

from app.modules.chatbot.service import ChatbotService


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/chatbot",
    tags=["Chatbot"]
)


def get_chatbot_service(
    db: Session = Depends(get_db)
):
    return ChatbotService(db)


@router.post(
    "/messages",
    response_model=ChatbotResponse,
    status_code=status.HTTP_200_OK
)
async def send_message(
    data: ChatbotRequest,
    service: ChatbotService = Depends(get_chatbot_service)
):

    try:

        answer = await service.send_message(
            question=data.message,
            numero_colis=data.numero_colis
        )

        return ChatbotResponse(
            question=data.message,
            response=answer,
            numero_colis=data.numero_colis
        )

    except RuntimeError:

        logger.exception("Échec du traitement du chatbot.")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Le chatbot est temporairement indisponible."
        )