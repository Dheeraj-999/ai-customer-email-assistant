# AI Customer Email Assistant

An AI-powered customer support email assistant built using Python, LangChain, Google Gemini, Pydantic, and FastAPI.

## Features

- Customer email classification.
- Sentiment and urgency detection.
- Email summarization and key-detail extraction.
- Automated reply draft generation.
- Pydantic structured output validation.
- Retry mechanism for invalid LLM responses.
- Business guardrails for sensitive emails.
- CLI and REST API interfaces.
- Human review flag for billing and refund emails.

## Tech Stack

- Python 3.13+
- LangChain
- Google Gemini
- Pydantic
- FastAPI
- Uvicorn
- uv

## Project Structure

```text
src/email_assistant/
├── app/
│   ├── api.py
│   └── cli.py
├── chains/
│   ├── analysis_chain.py
│   └── reply_chain.py
├── config/
│   └── config.py
├── data/
│   └── sample_emails.py
├── exceptions/
│   └── email_exceptions.py
├── guardrails/
│   ├── validation.py
│   └── business_rules.py
├── models/
│   ├── model.py
│   └── schemas.py
├── prompts/
│   ├── guidelines.py
│   └── prompts.py
├── services/
│   └── email_service.py
└── utils/
    └── token_limit.py
```

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Dheeraj-999/ai-customer-email-assistant.git
cd ai-customer-email-assistant
```

2. Install dependencies:

```bash
uv sync
```

3. Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_MODEL=your_gemini_model
```

Never commit your actual API key.

## Run the CLI

```bash
uv run python -m src.email_assistant.app.cli
```

## Run the FastAPI server

```bash
uv run uvicorn src.email_assistant.app.api:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoint

`POST /api/v1/emails/process`

Example request:

```json
{
  "customer_name": "Rahul",
  "subject": "Unable to log in",
  "body": "I cannot access my account."
}
```

## Workflow

1. Receive customer email.
2. Analyze email using Gemini.
3. Validate structured analysis using Pydantic.
4. Generate a reply draft.
5. Validate the generated reply.
6. Apply business guardrails.
7. Return analysis and reply draft.

## Important Note

This application generates reply drafts only. It does not automatically send emails or perform actual refunds, escalations, or other customer-support actions.
