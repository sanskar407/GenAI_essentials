# No LLM required for this demo - pure Python text transformation pipeline
# -------------------------------------------------------------------------

'''
Processing Customer Feedback for Analytics

Scenario:
A retail company collects free-text feedback from thousands of customers.
Before insights can be extracted for reporting, the feedback text must be:

  Cleaned    : Remove extra whitespace, emojis, non-text characters,
               and boilerplate responses (like "No comment.").
  Transformed: Standardize case, fix spelling, optionally translate.
  Formatted  : Shorten to a snippet for dashboards, flag negative sentiment.

RunnableLambda wraps a normal Python function so it can be used as a
LangChain runnable step.
RunnableSequence (and the | operator) composes multiple steps so output
from one becomes input to the next.
'''

import re
from langchain_core.runnables import RunnableSequence, RunnableLambda


# 1. Clean: Remove emojis, non-alphabetic characters, boilerplate responses
def clean_feedback(text):
    text = re.sub(r'[^\w\s-]', '', text)  # Remove emojis and most punctuations
    text = re.sub(r'\s+', ' ', text)       # Collapse multiple spaces
    if text.strip().lower() in ['no comment', 'n/a', '']:
        return ''
    return text.strip()


# 2. Transform: Standardize to title case for display
def to_title_case(text):
    return text.title()


# 3. Format: Short preview for dashboard; flag negative keywords
def format_feedback(text):
    negative_keywords = ['bad', 'terrible', 'poor', 'worst', 'never', 'not happy', 'disappointed']
    flagged = any(kw in text.lower() for kw in negative_keywords)
    preview = text[:60] + ("..." if len(text) > 60 else "")
    status = "[NEGATIVE]" if flagged else "[OK]"
    return f"{status} {preview}"


# Chain the three transformation steps.
# The | (pipe) operator composes runnables into a RunnableSequence,
# so the output of one step becomes the input of the next.
customer_feedback_chain = (
    RunnableLambda(clean_feedback)
    | RunnableLambda(to_title_case)
    | RunnableLambda(format_feedback)
)

# -- Example messy, emotional survey response --
customer_feedback = """
The customer service was TERRIBLE!!! I am never shopping here again!!
#disappointed #frustrated
"""

dashboard_output = customer_feedback_chain.invoke(customer_feedback)
print(dashboard_output)
# Output: [NEGATIVE] The Customer Service Was Terrible I Am Never Shoppi...