from llm import call_llm
from prompts import PLAN_PROMPT

def generate_plan(requirement):
    return call_llm(PLAN_PROMPT.format(requirement=requirement))
