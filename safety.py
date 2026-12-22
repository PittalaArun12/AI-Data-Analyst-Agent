"""Checks model-written code before we run it.

This blocks the obvious risks. It is NOT a full sandbox.
"""
import ast

BANNED_NAMES = {"open", "exec", "eval", "compile", "input", "__import__",
                "globals", "locals", "vars", "getattr", "setattr", "delattr",
                "breakpoint"}
BANNED_ATTRS = {"io", "os", "sys", "compat", "core", "testing", "eval",
                "savefig", "save", "load", "tofile"}
ALLOWED_TO = {"to_datetime", "to_numeric", "to_period", "to_timestamp",
              "to_frame", "to_list", "to_dict", "to_string"}


def check_code(code):
    """Return None if the code looks fine, otherwise the reason."""
    try:
        tree = ast.parse(code)
    except SyntaxError as err:
        return f"Syntax error: {err}"

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            return "Imports are not allowed"
        if isinstance(node, ast.Name):
            if node.id in BANNED_NAMES or node.id.startswith("__"):
                return f"'{node.id}' is not allowed"
        if isinstance(node, ast.Attribute):
            name = node.attr
            writes = name.startswith("to_") and name not in ALLOWED_TO
            if name.startswith(("_", "read_")) or writes or name in BANNED_ATTRS:
                return f"'.{name}' is not allowed"
    return None
