from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

from prompts import EVALUATION_PROMPT

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise ValueError("Hugging face token not found")

client = InferenceClient(
    model = "Qwen/Qwen2.5-7B-Instruct",
    token = HF_TOKEN
)

def evaluate_answers(answer_key: str, student_answers: str) -> str:
    
    messages = [
        {
            "role": "system",
            "content": EVALUATION_PROMPT
        },
        {
            "role": "user",
            "content":
            f"""
            ###Answer Key
            {answer_key}

            ###Student Answers
            {student_answers}
            """
        }
    ]

    response = client.chat_completion(
        messages=messages,
        max_tokens=2048,
        temperature=0
    )

    choice = response.choices[0]
    message = getattr(choice, "message", None)
    if message is None or getattr(message, "content", None) is None:
        raise ValueError("No content returned from chat completion response")

    return message.content.strip()

