
from studybuddy.kb import build_index, get_retriever

store = build_index()

question = "How can I read and write files using Python?"

# Normal similarity search
similarity_retriever = get_retriever(
    store,
    k=4,
    search_type="similarity",
)

# MMR search
mmr_retriever = get_retriever(
    store,
    k=4,
    search_type="mmr",
)

for name, retriever in [
    ("SIMILARITY SEARCH", similarity_retriever),
    ("MMR SEARCH", mmr_retriever),
]:
    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:250])
