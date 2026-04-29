from llm import call_llm
from prompts import TEST_PROMPT

def generate_tests(code):
    return call_llm(TEST_PROMPT.format(code=code))
