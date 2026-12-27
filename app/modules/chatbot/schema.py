from pydantic import BaseModel, Field


class ChatbotRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=2000
    )

    numero_colis: str | None = None


class ChatbotResponse(BaseModel):

    question: str

    response: str

    numero_colis: str | None = None