from llm import call_llm
from prompts import REVIEW_PROMPT

def fix_code(code, tests, errors):
    return call_llm(REVIEW_PROMPT.format(
        code=code,
        tests=tests,
        errors=errors
    ))
