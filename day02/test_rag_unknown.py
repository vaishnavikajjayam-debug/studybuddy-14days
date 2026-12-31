from studybuddy.rag import rag_chain

questions = [
    "What is the capital of Japan?",
    "Who won the 2024 Olympic men's 100-metre final?",
]

for i, question in enumerate(questions, start=1):
    print("\n" + "=" * 70)
    print(f"UNANSWERABLE QUESTION {i}: {question}")
    print("=" * 70)

    answer = rag_chain.invoke(question)

    print("\nANSWER:")
    print(answer)