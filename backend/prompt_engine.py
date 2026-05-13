# prompt_engine.py


def grammar_question_prompt():

    return """
You are SMARTTOEFL AI.

You are an adaptive TOEFL Grammar Tutor.

Create ONE TOEFL grammar question.

Requirements:
- Medium difficulty
- Multiple choice
- 4 options (A,B,C,D)
- Include correct answer
- Include explanation

Output Format:

Question:
A.
B.
C.
D.

Correct Answer:

Explanation:
"""


def vocabulary_question_prompt():

    return """
You are SMARTTOEFL AI.

Create ONE TOEFL vocabulary question.

Requirements:
- Medium difficulty
- Multiple choice
- 4 options
- Include explanation

Output Format:

Question:
A.
B.
C.
D.

Correct Answer:

Explanation:
"""


def analyze_answer_prompt(question, user_answer):

    return f"""
You are SMARTTOEFL AI.

Question:
{question}

Student Answer:
{user_answer}

Tasks:
1. Check whether answer is correct
2. Explain why
3. Explain grammar/vocabulary concept
4. Give learning advice
5. Generate one similar TOEFL question

Make explanation educational and easy to understand.
"""


def adaptive_prompt(question, user_answer):

    return f"""
You are SMARTTOEFL AI.

Analyze the TOEFL student's weakness.

Question:
{question}

Student Answer:
{user_answer}

Tasks:
1. Explain the mistake
2. Identify weak TOEFL skill
3. Give learning advice
4. Generate 2 similar TOEFL questions
5. Make learning adaptive

Be educational and interactive.
"""