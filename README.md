# AI Data Analyst Agent

Ask questions about a CSV in plain English. An LLM writes pandas code,
the app checks and runs it, and shows the answer, chart and code.

## Why
Simple business questions often wait for someone who can code.

## How it works
1. `app.py` loads the CSV and takes your question.
2. `agent.py` sends the column names, types and 3 sample rows to the model.
3. The model returns pandas code.
4. `safety.py` rejects imports, file access and similar risks.
5. The code runs on a copy of the data.
6. On failure, the error goes back to the model (3 tries in total).

## Setup
    python -m venv .venv
    .venv\Scripts\activate        # Mac/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env        # Mac/Linux: cp
    streamlit run app.py

Get a free-tier key from Google AI Studio and put it in `.env`.

## Test
    python -m pytest

## Questions to try
- Which city had the highest total sales?
- Show monthly sales as a line chart.
- Which product sells the most units?

The sample data is randomly generated, so it has no real business meaning.

## Limitations
- The code check is not a real sandbox. Run it locally, with trusted files.
- Sample rows are sent to the model, so do not upload private data.
- Code can run without errors and still be wrong. Verify the results.

## Next steps
Docker sandbox, chat history, Excel support, accuracy test on 20 questions.
