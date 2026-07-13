import re

def detect_intent(question: str) -> str:
    """
    Detect what the user wants to do 
    """

    q = question.lower()

    if any (word in q for word in [
        "quiz",
        "mcq",
        "multiple choice",
    ]):
        return "quiz"
    
    elif any(word in q for word in [
        "test",
        "exam",
        "question paper",
        "practice questions"
    ]):
        return "test"
    
    elif any(word in q for word in [
        "evaluate",
        "check my answers",
        "review my answers"
    ]):
        return "evaluation"
    
    elif any(word in q for word in [
        "answer key",
        "show answers",
        "show answer",
        "correct answers"
    ]):
        return "answers"
    
    return "general"


def clean_search_query(question: str) -> str:
    """
    Remove command words before sending the query
    to the retriever.
    """

    q = question.lower()

    remove_words = [
        "generate",
        "create",
        "give",
        "make",
        "please",
        "show",
    ]

    for word in remove_words:
        q = q.replace(word, "")

    return " ".join(q.split())


def validate_quiz(response: str) -> bool:
    """
    Check whether the quiz follows the expected format.
    """
  
    if "<ANSWER_KEY>" not in response:
        return False
    
    if "</ANSWER_KEY>" not in response:
        return False
    
    return True


def validate_test(response: str) -> bool:
    """
    Ensure the generated test contains all sections
    """

    required_sections = [
        "SECTION A",
        "SECTION B",
        "SECTION C"
    ]

    for section in required_sections:
        if section not in response:
            return False
        
    return True