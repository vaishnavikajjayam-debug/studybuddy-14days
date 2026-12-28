from langchain_community.document_loaders import TextLoader
from studybuddy.chains import summarise_chain

# Load our Python study notes
documents = TextLoader(
    "data/python_notes.txt",
    encoding="utf-8"
).load()

# Extract the document text
text = documents[0].page_content

# Generate summary
summary = summarise_chain.invoke({"text": text})

print("\n===== STUDYBUDDY DAY 8 SUMMARY =====")
print(summary)