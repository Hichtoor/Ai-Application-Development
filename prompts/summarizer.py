SUMMARIZER_PROMPT = """
Summarize the text below.
Keep the main ideas and important information.
Do not add any information that is not in the original text.
Write a clear and concise summary.

<text_area>
{text}
</text_area>
"""


def build_summary_prompt(text):
    return SUMMARIZER_PROMPT.format(text=text)

