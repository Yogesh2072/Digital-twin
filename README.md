# Digital Twin

An interactive AI career assistant that represents Yogesh Sharma as a professional digital twin. The application combines a personal career profile and LinkedIn data with an OpenAI chat model in a responsive Gradio interface.

Visitors can ask about work experience, technical skills, current projects, career interests, and ways to get in touch.

## Features

- **Career-focused conversations** — answers questions grounded in a personal summary and LinkedIn profile
- **Function calling** — records visitor contact details and unanswered questions
- **Pushover notifications** — sends follow-up and knowledge-gap alerts to the project owner
- **Custom Gradio interface** — includes dark/light styling, prompt examples, and responsive mobile support
- **Professional guardrails** — keeps conversations focused on career topics and avoids inventing missing information

## How It Works

1. `app.py` creates a Gradio chat interface and sends each visitor message to the OpenAI Chat Completions API.
2. `context.py` loads `summary.txt` and extracts text from `linkedin.pdf` to build the system prompt.
3. `tools.py` exposes two functions to the model:
   - `record_user_details` — records a visitor's email, name, and notes
   - `record_unknown_question` — records a question that could not be answered
4. Tool calls send notifications through Pushover.
5. `styles.py` provides the interface examples, custom CSS, and small JavaScript enhancements.

## Tech Stack

- Python
- Gradio
- OpenAI API
- PyPDF
- Pushover
- python-dotenv

## Prerequisites

- Python 3
- An OpenAI API key
- Optional: Pushover credentials for notifications

## Installation

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url>
cd Digital_twin
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key

# Optional, required only for Pushover notifications
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_application_token
```

Keep `.env` private and do not commit API keys or tokens.

### Personalize the Twin

The assistant's knowledge is currently derived from these files:

- `summary.txt` — the primary personal and career profile
- `linkedin.pdf` — additional LinkedIn profile information
- `context.py` — the system prompt and assistant behavior rules

Replace `summary.txt` and `linkedin.pdf` with your own profile information, then update the system prompt if the represented person's name or behavior should change.

## Run the Application

From the project root:

```bash
python3 app.py
```

Gradio will print a local URL, typically `http://127.0.0.1:7860`.

## Project Structure

```text
Digital_twin/
├── app.py          # Gradio app and OpenAI chat loop
├── context.py      # Loads profile data and builds the system prompt
├── tools.py        # Function definitions and Pushover notifications
├── styles.py       # Chat examples, CSS, and browser-side JavaScript
├── summary.txt     # Editable professional profile
├── linkedin.pdf    # Source data for LinkedIn experience
└── requirements.txt
```

## Privacy and Notifications

The Pushover tools are designed to notify the project owner when a visitor shares contact information or asks a question that the twin cannot answer.

Before deploying publicly, review:

- data collection and retention expectations
- whether visitors should see or consent to notification behavior
- Pushover credential handling
- OpenAI usage, billing, and data policies

## Troubleshooting

**OpenAI authentication error**

- Confirm that `OPENAI_API_KEY` exists in `.env`
- Restart the app after changing environment variables
- Verify that the API key has access to the configured model

**LinkedIn PDF text is missing**

- Confirm that `linkedin.pdf` remains in the project root
- Replace it with a text-readable PDF and restart the app

**Pushover notifications are not received**

- Confirm both `PUSHOVER_USER` and `PUSHOVER_TOKEN`
- Verify the Pushover keys in the Pushover dashboard

## Contributing

Contributions are welcome. Please open an issue or submit a pull request for improvements to:

- conversation quality or system prompt guardrails
- interface and accessibility
- profile loading and source integrations
- notification and follow-up workflows
