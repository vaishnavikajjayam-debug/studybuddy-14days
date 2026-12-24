
from studybuddy.chains import explain_chain, study_chain


# TEST 1: Run explain_chain on one topic
print("\n===== EXPLANATION CHAIN =====")

explanation = explain_chain.invoke({
    "level": "school",
    "topic": "embeddings"
})

print(explanation)


# TEST 2: Run study_chain on three topics using batch
print("\n===== STUDY CHAIN: BATCH TEST =====")

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print(f"\nTOPIC: {topic['topic']}")
    print(result)
    print("-" * 50)
