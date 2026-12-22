import pandas as pd

from agent import answer
from safety import check_code

df = pd.DataFrame({"city": ["A", "B", "A"], "sales": [10, 20, 30]})


def test_blocks_risky_code():
    for code in ["import os", "open('x')", "df.to_csv('x')",
                 "pd.read_csv('x')", "().__class__"]:
        assert check_code(code), code


def test_retries_after_error():
    replies = iter(["result = df['wrong'].sum()",
                    "result = df['sales'].sum()"])
    out = answer("total sales?", df, llm=lambda _: next(replies))
    assert out["ok"] and out["result"] == 60 and out["tries"] == 2
