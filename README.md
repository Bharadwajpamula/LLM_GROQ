# LLM Groq Workshop

A minimal Python command-line app that sends a question to Groq's
`openai/gpt-oss-20b` chat model and prints the response.

> This repository currently demonstrates a basic LLM chat call; it does not
> yet implement retrieval-augmented generation (RAG).

## Requirements

- Python 3
- A Groq API key

## Setup

1. Clone the repository and open its directory.
2. (Optional, recommended) Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```powershell
   python -m pip install langchain-groq python-dotenv
   ```

4. Create a `.env` file in the project directory and add your Groq API key:

   ```dotenv
   GROQ_API=your_groq_api_key
   ```

   Keep your real API key private. Do not commit the `.env` file or paste the
   key into source code.

## Run

```powershell
python llm_groq.py
```

Enter a question when prompted. The response is printed in the terminal.

## Project files

- `llm_groq.py` — loads the `.env` configuration, calls the Groq chat model,
  and prints the answer.
- `.env` — local API key configuration; create this yourself and keep it out of
  version control.
