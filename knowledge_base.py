import json
import os

KB_PATH = os.path.join(os.path.dirname(__file__), '../data/knowledge_base.json')


def load_knowledge_base():
    if not os.path.exists(KB_PATH):
        with open(KB_PATH, 'w') as f:
            json.dump({}, f, indent=4)

    with open(KB_PATH, 'r') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    return data


def get_answer(question: str):
    kb = load_knowledge_base()
    normalized_q = question.lower().strip()

    for key, answer in kb.items():
        if key.lower().strip() in normalized_q or normalized_q in key.lower().strip():
            return answer

    return None


def add_entry(question: str, answer: str):
    kb = load_knowledge_base()
    kb[question.strip()] = answer.strip()

    with open(KB_PATH, 'w') as f:
        json.dump(kb, f, indent=4)

    print(f"Knowledge base updated: '{question}' → '{answer}'")


def delete_entry(question: str):
    kb = load_knowledge_base()
    if question in kb:
        del kb[question]
        with open(KB_PATH, 'w') as f:
            json.dump(kb, f, indent=4)
        print(f"❌ Deleted question from knowledge base: '{question}'")
        return True
    return False


def show_all_entries():
    kb = load_knowledge_base()
    if not kb:
        print(" Knowledge base is empty.")
    else:
        print("\n Current Knowledge Base:")
        for q, a in kb.items():
            print(f"  Q: {q}\n  A: {a}\n")
