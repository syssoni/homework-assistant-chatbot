from collections import deque
import re
import os
from dotenv import load_dotenv


from huggingface_hub import InferenceClient


from database import get_retriever
from prompts import (
    GENERAL_PROMPT,
    QUIZ_PROMPT,
    TEST_PROMPT,
    EVALUATION_PROMPT,
)
from utils import (
    detect_intent,
    clean_search_query,
    validate_quiz,
    validate_test
)


load_dotenv()  
HF_TOKEN = os.getenv("HF_TOKEN")


if not os.getenv("HF_TOKEN"):
    raise ValueError("Please set huggingface api token environment variable")


client = InferenceClient(
        model="meta-llama/Llama-3.1-8B-Instruct",
        token=HF_TOKEN
)


max_history = 6
chat_history = deque(maxlen = 6)
def add_to_history(role: str, content: str):
    chat_history.append(
        {
            "role": role,
            "content" :content
        }
    )

    if len(chat_history) > max_history:
        chat_history.pop()


def clear_history():
    chat_history.clear()


def get_history():
    return chat_history.copy()


last_answer_key = ""

def save_answer_key(answer_key):
    
    global last_answer_key 
    last_answer_key = answer_key


def get_last_answer():
    return last_answer_key


def get_prompt(intent):
    
    prompts = {
        "general": GENERAL_PROMPT,
        "quiz": QUIZ_PROMPT,
        "test": TEST_PROMPT,
        "evaluation": EVALUATION_PROMPT
    }

    return prompts.get(intent, GENERAL_PROMPT)


def retrieve_context(question: str) -> str:
    
    search_query = clean_search_query(question)
    
    retriever = get_retriever()

    if retriever is None:
        return ""

    docs = retriever.invoke(search_query)

    if not docs:
        return ""
    
    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    return context


def call_llm(prompt, context, question, intent) -> str:
    answer = ""

    for _ in range(3):
        messages = [
            {
                "role": "system",
                "content": prompt
            }
        ]

        if intent == "general":
            messages.extend(get_history())

        messages.append(
            {
                "role": "user",
                "content":
                f"""
                ### Study Material
                {context}

                ### Student Question
                {question}
                """
            }
        )

        try:
            response = client.chat_completion(
                messages=messages,
                max_tokens=2048,
                temperature=0
            )

            answer = (
                response.choices[0].message.content.strip()
                if response.choices[0].message.content
                else ""
            )

        except Exception as e:
            return f"Error generating response: {str(e)}"
        
       
        if intent == "quiz":
            if validate_quiz(answer):
                break
        
        elif intent == "test":
            if validate_test(answer):
                break
        
        else:
            break


    add_to_history("user", question)
    add_to_history("assistant", answer)

    return answer

def ask(question: str):
    
    intent = detect_intent(question)

    prompt = get_prompt(intent)

    if intent == "answers":

        answer_key = get_last_answer()

        if answer_key:
            return answer_key

        return "No answer key has been generated yet"

    context = retrieve_context(question)

    if not context:
        return(
            "I couldn't find relevant information "
            "in the uploaded study material"
        ) 
    
    response = call_llm(
        prompt,
        context,
        question,
        intent
    )

    if intent == "quiz":
        response = save_test(response)

    return response


def save_test(response: str):

    pattern = r"<ANSWER_KEY>(.*?)</ANSWER_KEY>"

    match = re.search(
        pattern,
        response,
        re.DOTALL
    )

    if not match:
        return response
    
    answer_key = match.group(1).strip()

    save_answer_key(answer_key)

    quiz = re.sub(
        pattern,
        "",
        response,
        flags = re.DOTALL
    )

    return quiz.strip()




