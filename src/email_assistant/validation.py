
from langchain_core.exceptions import OutputParserException


def invoke_with_retry(
    prompt,
    llm,
    parser,
    inputs: dict,
    max_retries: int = 1
):
    for attempt in range(max_retries + 1):

        try:
            # Generate response using the LLM
            response = (prompt | llm).invoke(inputs)

            # Parse and validate the response
            result = parser.invoke(response)

            return result

        except OutputParserException as error:

            # Stop if retry limit is reached
            if attempt == max_retries:
                raise ValueError(
                    f"Output validation failed after "
                    f"{max_retries + 1} attempts: {error}"
                ) from error

            # Pass the validation error for the next attempt
            inputs["validation_error"] = str(error)
