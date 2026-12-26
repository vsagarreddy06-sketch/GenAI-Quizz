
import json
import re
from ai_engine import generate_text


def generate_quiz(
    text,
    mcq_count,
    tf_count,
    blank_count,
    difficulty
):
    total = mcq_count + tf_count + blank_count

    if total < 1:
        raise ValueError("Select at least one question.")

    if not text or not text.strip():
        raise ValueError("Document text is empty.")

    prompt = f"""
You are an expert quiz generator.

Read the study material below and create exactly {total} questions.

Question distribution:
- MCQ: {mcq_count}
- True/False: {tf_count}
- Fill in the Blanks: {blank_count}

Difficulty: {difficulty}

Return ONLY valid JSON in this format:

{{
  "questions": [
    {{
      "type": "MCQ",
      "question": "Question text?",
      "options": ["A", "B", "C", "D"],
      "answer": "A",
      "explanation": "Short explanation."
    }},
    {{
      "type": "True/False",
      "question": "Statement.",
      "options": ["True", "False"],
      "answer": "True",
      "explanation": "Short explanation."
    }},
    {{
      "type": "Fill in the Blanks",
      "question": "A ____ is used for ...",
      "options": [],
      "answer": "correct answer",
      "explanation": "Short explanation."
    }}
  ]
}}

Rules:
1. Use only the supplied study material.
2. Follow the exact question counts.
3. MCQs must have exactly four options.
4. True/False questions must have two options.
5. Fill in the Blanks questions must contain ____.
6. Provide the correct answer and a short explanation.
7. Do not repeat questions.

STUDY MATERIAL:
{text[:25000]}
"""

    response = generate_text(prompt)

    # Remove optional Markdown code fences
    response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response.strip(),
        flags=re.IGNORECASE
    )

    try:
        data = json.loads(response)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned invalid JSON. Please try again."
        ) from error

    questions = data.get("questions", [])

    if not isinstance(questions, list):
        raise ValueError("Invalid question format.")

    if len(questions) != total:
        raise ValueError(
            f"Expected {total} questions, but received {len(questions)}."
        )

    # Validate every question
    for question in questions:

        q_type = question.get("type")
        q_text = question.get("question")
        options = question.get("options", [])
        answer = question.get("answer")

        if not q_text or not answer:
            raise ValueError("A question or answer is missing.")

        if q_type == "MCQ":
            if len(options) != 4 or answer not in options:
                raise ValueError("Invalid MCQ options or answer.")

        elif q_type == "True/False":
            if options != ["True", "False"]:
                raise ValueError("Invalid True/False options.")
            if answer not in options:
                raise ValueError("Invalid True/False answer.")

        elif q_type == "Fill in the Blanks":
            if "____" not in q_text:
                raise ValueError("Blank question must contain ____.")

        else:
            raise ValueError("Unknown question type.")

    return questions
