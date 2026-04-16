# Multi-Agent FAQ Chatbot

A lightweight, assignment-ready chatbot that answers only from an approved FAQ knowledge base. The project is framed as a multi-agent system: a classifier agent identifies the type of query, a router directs the request, and a response agent returns an answer grounded in the dataset.

## Problem Statement

Many FAQ bots feel helpful until they answer something incorrectly. This project was built to avoid that problem. Instead of making up responses, the chatbot looks for relevant content in an approved FAQ dataset and answers only when it finds a strong match. If it cannot find a reliable answer, it says so directly.

The target users are customers or students who need quick, trustworthy answers to common questions such as services, timings, eligibility, contact methods, and support requests.

## Project Structure

- `chatbot.py` - main runnable script
- `data.json` - sample FAQ knowledge base
- `requirements.txt` - dependencies
- `README.md` - setup and usage guide
- `.gitignore` - ignored files for Git
- `LICENSE` - MIT License

## Architecture

The chatbot is organized into three simple agents:

1. **Classifier Agent**  
   Checks whether the user input looks like a greeting, a help request, an exit command, or an FAQ query.

2. **Router Agent**  
   Sends the query to the correct handler.

3. **Response Agent**  
   Retrieves the most relevant FAQ entry and returns a grounded response.

### Flow

User -> Classifier Agent -> Router Agent -> Response Agent -> Final Answer

## Setup

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
python chatbot.py
```

## Example Interaction

```text
Welcome to the Multi-Agent FAQ Chatbot.
Type 'exit' to quit.

You: what services do you offer?
Bot: We provide healthcare, education, food support, and counseling services.

You: how can i contact support?
Bot: You can reach support by email at support@example.org or by phone at (555) 010-2026.

You: can you tell me the weather?
Bot: I could not find a reliable answer in the approved FAQ knowledge base.
```

## Why this fits the assignment

- Clear problem statement
- Python implementation in `chatbot.py`
- Approved FAQ dataset in `data.json`
- Local setup instructions
- Working demonstration without external APIs
- Multi-agent framing with simple, readable code

## Suggested GitHub repository name

`multi-agent-faq-chatbot`
