"""The agent: ask the LLM for code, run it, and retry if it fails."""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from safety import check_code

SAFE_BUILTINS = {f.__name__: f for f in (
    len, range, min, max, sum, sorted, round, abs, list, dict, set, tuple,
    str, int, float, bool, enumerate, zip)}


def describe(df):
    """A short summary of the data. Only this is sent to the LLM."""
    cols = "\n".join(f"- {c} ({t})" for c, t in df.dtypes.items())
    return f"Rows: {len(df)}\nColumns:\n{cols}\nSample:\n{df.head(3)}"


def ask_llm(prompt):
    from google import genai
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model = os.getenv("GEMINI_MODEL", "gemini-flash-latest")
    return client.models.generate_content(model=model, contents=prompt).text


def extract_code(reply):
    match = re.search(r"```(?:python)?\s*(.*?)```", reply, re.DOTALL)
    return (match.group(1) if match else reply).strip()


def run_code(code, df):
    problem = check_code(code)
    if problem:
        raise ValueError(problem)
    plt.close("all")
    env = {"__builtins__": SAFE_BUILTINS, "df": df.copy(), "pd": pd, "plt": plt}
    exec(code, env)
    if "result" not in env:
        raise ValueError("Code did not set a variable called result")
    fig = plt.gcf() if plt.get_fignums() else None
    return env["result"], fig


def answer(question, df, llm=ask_llm, max_tries=3):
    prompt = f"""You are a data analyst. A pandas DataFrame `df` is loaded.
{describe(df)}

Question: {question}

Write Python code that answers it.
- pd and plt are available. Do not import anything or read/write files.
- Store the answer in a variable called result.
- Draw a matplotlib chart only if it helps.
Return only the code."""

    error = None
    for attempt in range(1, max_tries + 1):
        full = prompt
        if error:
            full += f"\n\nYour last code:\n{code}\nfailed with: {error}\nFix it."
        code = extract_code(llm(full))
        try:
            result, fig = run_code(code, df)
            return {"ok": True, "result": result, "fig": fig,
                    "code": code, "tries": attempt}
        except Exception as err:
            error = str(err)
    return {"ok": False, "error": error, "code": code, "tries": max_tries}
