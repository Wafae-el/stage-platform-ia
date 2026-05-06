from retrieval import get_context
from generation import generate_answer

def main():
    print("=== ASSISTANT RAG STAGE-PLATFORM (Wafae) ===")
    while True:
        q = input("\nPosez votre question (ou 'q' pour quitter) : ")
        if q.lower() == 'q': break
        context, docs = get_context(q)
        print(f" {len(docs)} chunks récupérés pour validation.")
        ans = generate_answer(q, context)
        print(f"\nIA : {ans}")

if __name__ == "__main__": main()