
from studybuddy.kb import build_index

store = build_index()


questions = [
    "How do I define a reusable function in Python?",
    "What are the differences between Python lists and dictionaries?",
    "How can I read and write files using Python?",
    "How do I handle errors and exceptions in Python?",
    "What are Python modules and how can I reuse code from them?",
]


for i, question in enumerate(questions, 1):
    print("\n" + "=" * 80)
    print(f"QUESTION {i}: {question}")
    print("=" * 80)

    results = store.similarity_search(question, k=2)

    for j, doc in enumerate(results, 1):
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "N/A")

        print(f"\nResult {j}")
        print(f"Source: {source}")
        print(f"Page: {page}")
        print(f"Content: {doc.page_content[:400]}")
