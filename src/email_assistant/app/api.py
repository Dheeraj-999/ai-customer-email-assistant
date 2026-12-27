
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .services.email_service import process_email


# Create the FastAPI application
app = FastAPI(
    title="AI Customer Email Assistant",
    description="Analyze customer emails and generate reply drafts",
    version="1.0.0"
)


# Define the structure of incoming API requests
class EmailRequest(BaseModel):
    customer_name: str = Field(min_length=1)
    subject: str = Field(min_length=1)
    body: str = Field(min_length=1)


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Process customer email endpoint
@app.post("/api/v1/emails/process")
def process_customer_email(email: EmailRequest):

    try:
        # Call our existing email service
        result = process_email(
            customer_name=email.customer_name,
            subject=email.subject,
            body=email.body
        )

        # Return analysis and reply draft
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to process email: {str(error)}"
        )
