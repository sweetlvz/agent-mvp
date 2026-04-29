from llm import call_llm
from prompts import CODE_PROMPT

def generate_code(plan):
    return call_llm(CODE_PROMPT.format(plan=plan))
