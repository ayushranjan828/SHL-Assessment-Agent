import json
import logging

from mistralai import Mistral

from app.config import (
    MISTRAL_API_KEY,
    MISTRAL_MODEL,
)

logger = logging.getLogger(__name__)


class MistralService:

    def __init__(self):

        if not MISTRAL_API_KEY:
            raise ValueError(
                "MISTRAL_API_KEY is missing."
            )

        self.client = Mistral(
            api_key=MISTRAL_API_KEY
        )

        self.model = MISTRAL_MODEL

    # -----------------------------------------------------

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
    ) -> str:

        try:

            response = self.client.chat.complete(
                model=self.model,
                temperature=temperature,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": user_prompt,
                    },
                ],
            )

            return response.choices[0].message.content

        except Exception as e:

            logger.exception(e)

            return (
                "I encountered an error while "
                "processing your request."
            )

    # -----------------------------------------------------

    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
    ):

        response = self.generate(
            system_prompt,
            user_prompt,
        )

        try:

            return json.loads(response)

        except Exception:

            return {
                "reply": response,
                "recommendations": [],
                "end_of_conversation": False,
            }


mistral_service = MistralService()