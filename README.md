# AI Customer Email Assistant

## 1. Introduction

The **AI Customer Email Assistant** is an AI-powered application developed using Python, LangChain, and Google Gemini. It automates the process of analyzing incoming customer emails and generating professional reply drafts.

The application understands customer requests, classifies emails based on category, sentiment, and urgency, extracts important information, and generates context-aware responses using predefined customer support guidelines.

It uses Pydantic for structured output validation and includes a retry mechanism to handle invalid LLM responses.

The application supports two ways of processing emails:

- **Command Line Interface (CLI):** Accept sample emails or enter custom customer emails.
- **REST API:** Submit customer emails through FastAPI and receive structured JSON responses.

**Note:** This application generates reply drafts only. It does not send emails.

---

## 2. Project Objectives

- Understand and implement LangChain workflows.
- Integrate Google Gemini as the LLM provider.
- Build separate chains for email analysis and reply generation.
- Generate structured LLM responses using Pydantic.
- Implement output validation and retry handling.
- Develop a reusable service layer.
- Expose functionality through CLI and REST API.

---

## 3. Technologies Used

| Technology             | Purpose                                        |
| ---------------------- | ---------------------------------------------- |
| Python                 | Core programming language                      |
| LangChain              | Build LLM chains and manage prompts            |
| Google Gemini          | Generate AI-powered analysis and replies       |
| langchain-google-genai | Integrate Gemini with LangChain                |
| Pydantic               | Define schemas and validate structured outputs |
| Pydantic Settings      | Manage application configuration               |
| python-dotenv          | Load environment variables                     |
| FastAPI                | Build REST API endpoints                       |
| Uvicorn                | Run the FastAPI application                    |
| uv                     | Python dependency and project management       |

---

## 4. Features Implemented

| No. | Feature             | Implementation                                                                 |
| --- | ------------------- | ------------------------------------------------------------------------------ |
| 1   | Project Setup       | Initialized Python project and installed dependencies using uv                 |
| 2   | Pydantic Schemas    | Defined EmailAnalysis, ReplyDraft, and EmailResponse models                    |
| 3   | Sample Emails       | Created sample customer emails for testing                                     |
| 4   | Support Guidelines  | Defined predefined customer support response guidelines                        |
| 5   | Gemini Integration  | Connected Google Gemini using LangChain                                        |
| 6   | Prompt Engineering  | Created separate prompts for analysis and reply generation                     |
| 7   | Analysis Chain      | Classified emails, identified sentiment and urgency, and extracted key details |
| 8   | Reply Chain         | Generated professional customer reply drafts                                   |
| 9   | Output Validation   | Validated LLM responses using PydanticOutputParser                             |
| 10  | Retry Mechanism     | Retried LLM generation once when output validation failed                      |
| 11  | Email Service Layer | Combined analysis and reply generation into a reusable service                 |
| 12  | CLI Application     | Supported sample email selection and custom email input                        |
| 13  | FastAPI Integration | Exposed email processing and health-check endpoints                            |
| 14  | API Testing         | Tested endpoints using Postman                                                 |

---

## 5. Project Architecture

```text
Customer Email
      |
      v
  Input Layer
  CLI / FastAPI
      |
      v
  Email Service
      |
      +----------------------+
      |                      |
      v                      v
 Analysis Chain          Reply Chain
      |                      |
      v                      |
 Email Analysis              |
      |                      |
      +------ Analysis ------+
                             |
                      Support Guidelines
                             |
                             v
                      Reply Generation
                             |
                             v
                      Pydantic Validation
                             |
                             v
                      Final Email Response
                             |
                             v
                      CLI / JSON Response
```

---

## 6. Project Structure

```text
ai-customer-email-assistant/
│
├── src/
│   └── email_assistant/
│       ├── __init__.py
│       ├── config.py
│       ├── model.py
│       ├── schemas.py
│       ├── prompts.py
│       ├── sample_emails.py
│       ├── guidelines.py
│       ├── validation.py
│       ├── cli.py
│       ├── api.py
│       │
│       ├── chains/
│       │   ├── __init__.py
│       │   ├── analysis_chain.py
│       │   └── reply_chain.py
│       │
│       └── services/
│           ├── __init__.py
│           └── email_service.py
│
├── test_gemini.py
├── test_reply.py
├── test_service.py
│
├── .env
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 7. Installation and Setup

### Prerequisites

- Python 3.11 or above
- uv package manager
- Google Gemini API key

### Step 1: Clone the repository

```bash
git clone <your-repository-url>
cd ai-customer-email-assistant
```

### Step 2: Install dependencies

```bash
uv sync
```

### Step 3: Configure environment variables

Create a `.env` file in the root directory.

```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_MODEL=your_model_name
```

Replace the placeholder values with your actual Gemini API key and supported model ID.

**Security:** Never commit your `.env` file or expose your API key publicly.

---

## 8. Running the Application

### Option 1: Run using CLI

```bash
uv run python -m src.email_assistant.cli
```

The CLI provides three options:

1. Select a sample customer email.
2. Enter a custom customer email.
3. Exit the application.

The application processes the selected email and displays the analysis and generated reply draft.

### Option 2: Run using FastAPI

Start the server:

```bash
uv run uvicorn src.email_assistant.api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 9. API Endpoints

| Method | Endpoint                 | Description                                   |
| ------ | ------------------------ | --------------------------------------------- |
| GET    | `/health`                | Checks API health                             |
| POST   | `/api/v1/emails/process` | Analyzes an email and generates a reply draft |

### Example: Process Customer Email

**Endpoint:**

```text
POST http://127.0.0.1:8000/api/v1/emails/process
```

**Request Body:**

```json
{
  "customer_name": "Dheeraj",
  "subject": "Payment deducted but order not confirmed",
  "body": "I paid 2499 for my order yesterday. The money was deducted, but my order is still showing as pending. Please help."
}
```

**Expected Response Structure:**

```json
{
  "analysis": {
    "category": "billing",
    "sentiment": "negative",
    "urgency": "medium",
    "summary": "The customer reports a payment deduction without order confirmation.",
    "key_details": ["Payment amount: 2499", "Order confirmation is pending"]
  },
  "reply": {
    "subject": "Re: Payment deducted but order not confirmed",
    "body": "Dear Dheeraj, ...",
    "needs_human_review": true
  }
}
```

_Note: The actual classification and generated reply depend on the LLM response._

---

## 10. Testing

The project includes standalone Python scripts for checking individual components and the complete email-processing workflow.

### Test 1: Gemini Connection

```bash
uv run python test_gemini.py
```

Verifies that the application can communicate with Google Gemini.

### Test 2: Reply Generation

```bash
uv run python test_reply.py
```

Checks whether the reply chain generates a structured customer reply.

### Test 3: Complete Email Service

```bash
uv run python test_service.py
```

Tests the complete workflow:

- Email analysis.
- Reply generation.
- Combining both results into an EmailResponse object.

### Test 4: API Health Check

Start the FastAPI server and send:

```text
GET http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

### Test 5: API Email Processing

Send a POST request through Postman:

```text
POST http://127.0.0.1:8000/api/v1/emails/process
```

Select **Body → raw → JSON**, provide customer email details, and verify the returned analysis and reply draft.

**Note:** The validation retry mechanism is implemented in `validation.py`. A dedicated automated retry test has not been included.

---

## 11. Output Validation and Retry Mechanism

The application uses Pydantic models to enforce the expected structure of LLM responses.

Two separate output schemas are used:

- `EmailAnalysis`: Validates category, sentiment, urgency, summary, and key details.
- `ReplyDraft`: Validates reply subject, body, and human-review requirement.

If the generated response fails parsing or validation:

1. The validation error is captured.
2. The error is passed back to the LLM through the prompt.
3. The LLM gets one additional attempt to generate a valid response.
4. If validation fails again, the application raises a clear error.

---

## 13. Conclusion

This project demonstrates how LangChain can be used to build a practical LLM-powered application with structured outputs, prompt engineering, Pydantic validation, retry handling, and API integration.

It provides a foundation for developing more advanced AI-powered customer support applications while keeping human review in the workflow for sensitive customer requests.
