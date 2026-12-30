
from studybuddy.kb import build_index

store = build_index()

question = "How can I read and write files using Python?"

for k in [2, 6]:
    print("\n" + "=" * 70)
    print(f"SEARCH RESULTS WITH k={k}")
    print("=" * 70)

    results = store.similarity_search(question, k=k)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:250])
