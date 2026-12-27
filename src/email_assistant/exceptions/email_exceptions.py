
# Base exception for the email assistant
class EmailAssistantException(Exception):
    """Base exception for all application errors."""

# Raised when customer input is invalid
class InvalidEmailInputError(EmailAssistantException):
    """Invalid customer email input."""

# Raised when the LLM output cannot be validated
class OutputValidationError(EmailAssistantException):
    """LLM generated an invalid output."""

# Raised when the LLM fails to generate a response
class LLMServiceError(EmailAssistantException):
    """Error while communicating with the LLM."""

# Raised when email processing fails
class EmailProcessingError(EmailAssistantException):
    """Error while processing a customer email."""