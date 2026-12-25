from src.email_assistant.model import llm


def test_gemini_connection():

    print("Sending request to Gemini...")

    response = llm.invoke(
        "Explain what an AI customer email assistant does in 2 sentences."
    )

    print("\nGemini Response:")
    print(response.text)


if __name__ == "__main__":
    test_gemini_connection()