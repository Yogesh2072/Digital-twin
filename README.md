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

- Python 3.12
- uv
- Gradio
- OpenAI API
- PyPDF
- Pushover
- python-dotenv
- Managed with `pyproject.toml` and `uv.lock`

## Prerequisites

- [uv](https://docs.astral.sh/uv/)
- Python 3.12
- An OpenAI API key
- Optional: Pushover credentials for notifications

## Installation

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url>
cd Digital_twin
```

Install dependencies and create the project environment from the lockfile:

```bash
uv sync --locked
```

`uv` uses `.python-version` and `pyproject.toml` to provision the correct Python version and environment. The lockfile ensures reproducible dependency versions.

To include the optional development dependencies:

```bash
uv sync --locked --group dev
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

From the project root, run the app through `uv`:

```bash
uv run app.py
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
├── pyproject.toml  # Python and dependency configuration
├── uv.lock         # Reproducible dependency lockfile
└── .python-version # Project Python version
```

## Dependency Management

Add or update dependencies with `uv`:

```bash
uv add <package-name>
uv remove <package-name>
```

For a new development-only dependency:

```bash
uv add --dev <package-name>
```

Use `uv sync --locked` after pulling dependency changes to update the environment from `uv.lock`.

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
