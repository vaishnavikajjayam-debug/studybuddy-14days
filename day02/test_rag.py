from studybuddy.rag import rag_chain

questions = [
    "How do I define a reusable function in Python?",
    "What are the differences between Python lists and dictionaries?",
    "How can I read and write files using Python?",
    "How do I handle errors and exceptions in Python?",
    "What are Python modules and how can I reuse code from them?",
]

for i, question in enumerate(questions, start=1):
    print("\n" + "=" * 70)
    print(f"QUESTION {i}: {question}")
    print("=" * 70)

    try:
        answer = rag_chain.invoke(question)
        print("\nANSWER:")
        print(answer)

    except Exception as e:
        print(f"\nERROR: {e}")