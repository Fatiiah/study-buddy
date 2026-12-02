# Study Buddy – Mistral AI Study Assistant

## Project Overview

Study Buddy is a command-line AI study assistant powered by Mistral AI. It helps students understand academic concepts through simple explanations, examples and interactive conversations.

The assistant maintains conversation history during a session, allowing students to ask follow-up questions without repeatedly explaining the context.

## Features

- Friendly AI tutor personality.
- Powered by Mistral Small (`mistral-small-latest`).
- Secure API key management using environment variables.
- Conversation memory using a messages list.
- Configurable generation temperature and token limit.
- Error handling for API and network failures.
- Interactive command-line interface.
- Exit commands (`quit` and `exit`).

## Technologies Used

- Python
- Mistral AI API
- Mistral Python SDK
- python-dotenv

## Project Structure

```text
study-buddy/
├── study_buddy.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd study-buddy
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_api_key_here
```

Obtain an API key from https://console.mistral.ai/.

Never upload your actual `.env` file to GitHub.

### 5. Run the application

```bash
python study_buddy.py
```

## Conversation Memory

Study Buddy stores messages using a Python list.

It maintains three message roles:

- System: Defines the tutor's personality and behaviour.
- User: Stores student questions.
- Assistant: Stores AI-generated responses.

Previous messages are included in subsequent API requests to provide conversational context.

Conversation history is maintained for the duration of the running session.

## Generation Settings

| Setting | Value |
|---|---|
| Model | mistral-small-latest |
| Temperature | 0.3 |
| Maximum tokens | 500 |

## Error Handling

API calls are wrapped in try/except blocks to handle network errors and API failures gracefully.

## Testing

The assistant can be tested with connected questions to verify that it remembers previous conversation turns.

Example:

1. What is DNA?
2. What are its four nitrogenous bases?
3. How do these bases pair with each other?

## Security

- API keys are stored in `.env`.
- Environment files are excluded through `.gitignore`.
- API credentials are never hardcoded in the Python source.

## Future Improvements

- Persistent conversation history.
- Support for multiple AI providers.
- Customizable tutor personalities.
- Subject-specific learning modes.
- Quiz generation and revision assistance.

## Author

Fatiah Shehu


