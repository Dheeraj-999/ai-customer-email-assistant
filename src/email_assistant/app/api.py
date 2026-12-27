
from fastapi import FastAPI, HTTPException

from ..models.schemas import EmailRequest
from ..services.email_service import process_email
from ..exceptions.email_exceptions import (
    EmailAssistantException,
)

app = FastAPI(
    title="AI Customer Email Assistant",
    description="Analyze customer emails and generate reply drafts.",
    version="1.0.0"
)

@app.get("/home")
def home():
    return {
        "message": "Welcome to AI Customer Email Assistant!",
        "status": "Application is running"
    }

@app.post("/api/v1/emails/process")
def process_customer_email(email: EmailRequest):
    """
    Accept a customer email and return its analysis and reply draft.
    """

    try:
        result = process_email(
            customer_name=email.customer_name,
            subject=email.subject,
            body=email.body
        )

        return result

    except EmailAssistantException as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        ) from error
