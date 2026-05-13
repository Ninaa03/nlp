def generate_grammar_prompt(
    context,
    weakness_focus,
    difficulty,
    category
):

    prompt = f"""
You are an official TOEFL question maker.

Use this TOEFL grammar knowledge:

{context}

Focus on this user weakness:

{weakness_focus}

Generate EXACTLY ONE TOEFL Structure multiple choice question.

IMPORTANT RULES:
- DO NOT ask essay questions
- DO NOT ask open-ended questions
- MUST be multiple choice
- MUST contain a blank (____)
- MUST contain 4 answer options
- ONLY one correct answer
- Academic English style
- TOEFL grammar style
- Keep question short

GOOD EXAMPLE:

Question:
The professor, together with his students, ____ attending the seminar.

Options:
A. are
B. were
C. is
D. have

Correct Answer:
C

Explanation:
The subject is singular ("professor"), so use singular verb "is".

NOW GENERATE A NEW QUESTION.

Difficulty: {difficulty}
Category: {category}

Return ONLY valid JSON.

Format:

{{
  "question": "",
  "options": [
    "",
    "",
    "",
    ""
  ],
  "correct_answer": "",
  "explanation": ""
}}
"""

    return prompt