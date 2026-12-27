
from langchain_core.exceptions import OutputParserException

from ..exceptions.email_exceptions import (
    LLMServiceError,
    OutputValidationError
)


def invoke_with_retry(
    prompt,
    llm,
    parser,
    inputs: dict,
    max_retries: int = 1
):
    """
    Invoke the LLM, validate its output, and retry
    if the output does not match the expected schema.
    """

    for attempt in range(max_retries + 1):

        try:
            # Generate response using the LLM
            response = (prompt | llm).invoke(inputs)

        except Exception as error:
            raise LLMServiceError(
                "Failed to generate a response from the LLM."
            ) from error

        try:
            # Parse and validate the LLM response
            result = parser.invoke(response)

            return result

        except OutputParserException as error:

            # Stop when retry limit is reached
            if attempt == max_retries:
                raise OutputValidationError(
                    f"Output validation failed after "
                    f"{max_retries + 1} attempts."
                ) from error

            # Pass validation error to the LLM for correction
            inputs["validation_error"] = str(error)
