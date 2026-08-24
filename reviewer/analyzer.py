from reviewer.prompt import build_prompt
from reviewer.llm import review_code
from reviewer.formatter import format_review

def analyze(code, language):

    prompt = build_prompt(code, language)

    result = review_code(prompt)

    formatted = format_review(result)

    return formatted