# Day 9 - Split Text and Turn It Into Embeddings

## 1. What I Learned

- Documents are split into smaller chunks to make searching and retrieval more efficient.
- RecursiveCharacterTextSplitter tries to preserve natural boundaries such as paragraphs and sentences.
- Chunk size controls the maximum approximate number of characters in each chunk.
- Chunk overlap preserves some context between consecutive chunks.
- Embeddings convert text into numerical vectors that represent semantic meaning.
- Cosine similarity measures how similar two vectors are. Higher scores generally indicate greater semantic similarity.

## 2. Chunking Experiment

I tested three chunk sizes with an overlap of 200 characters.

### Combined document collection

The collection contained 156 documents: 155 PDF pages and one text file.

| Chunk Size | Total Chunks |
|------------|--------------|
|    300     |     2670     |
|    1000    |     438      |
|    2000    |     247      |

### Python notes text file only

| Chunk Size | Text File Chunks |
|------------|------------------|
|     300    |        6         |
|     1000   |        2         |
|     2000   |        1         |

### Boundary observations

I inspected sample chunks from the Python notes file. The recursive splitter generally preserved paragraph and sentence boundaries in the inspected examples. The 300-character setting created more chunks, while 2000 characters kept the complete notes in one chunk.

### Chosen configuration

- Chunk size: 1000
- Chunk overlap: 200

I chose 1000 characters because it provides a reasonable balance between chunk count and context. It produced 438 chunks across the combined document collection, compared with 2670 at size 300 and 247 at size 2000.

## 3. Embedding Experiment

I initially explored Hugging Face sentence-transformer embeddings. However, Windows Application Control blocked a PyTorch DLL in my environment.

I therefore used Ollama locally with the `nomic-embed-text` model.

Embedding model: `nomic-embed-text`

Vector dimensions: 768

### Test sentences

| Label |                         Sentence                        |
|-------|---------------------------------------------------------|
|   A   |          Python is a popular programming language.      |
|   B   |      Python is used to write software and applications. |
|   C   |         Programming with Python is easy for beginners.  |
|   D   |            Dogs are friendly and loyal animals.         |
|   E   |            The weather is sunny and warm today.         |
|   F   |           Cooking pasta requires boiling water.         |

### Cosine similarity scores

| Pair|  Score |
|-----|--------|
| A-B | 0.8205 |
| A-C | 0.7936 |
| A-D | 0.4962 |
| A-E | 0.5166 |
| A-F | 0.4902 |
| B-C | 0.7291 |
| B-D | 0.4485 |
| B-E | 0.4737 |
| B-F | 0.4845 |
| C-D | 0.4690 |
| C-E | 0.4977 |
| C-F | 0.4734 |
| D-E | 0.5127 |
| D-F | 0.3114 |
| E-F | 0.4409 |

### Observations

- Highest similarity: A-B = 0.8205.
- Second highest: A-C = 0.7936.
- Lowest similarity: D-F = 0.3114.
- The Python-related sentences had higher similarities with one another than with the unrelated sentences.

### Surprising observation

A-E scored 0.5166, even though one sentence is about Python programming and the other is about sunny weather. This demonstrates that embeddings can assign moderate similarity to sentences from different topics.

## 4. StudyBuddy Implementation

Created `studybuddy/kb.py` with two functions:

- `split_docs(docs)`: splits documents using RecursiveCharacterTextSplitter with chunk size 1000 and overlap 200.
- `get_embeddings()`: returns the local Ollama embedding model `nomic-embed-text`.

### Verification

- Original documents loaded: 156.
- Chunks generated: 438.
- Embedding generation: successful.
- Embedding vector dimensions: 768.

## 5. Key Takeaways

- Smaller chunks create more searchable pieces but can increase processing overhead.
- Larger chunks preserve more context but produce fewer retrieval units.
- Overlap helps preserve context between chunks.
- Embeddings help compare meaning rather than just matching exact words.
- Local Ollama embeddings provide a practical alternative when PyTorch cannot run in a restricted Windows environment.

Day 9 completed: document chunking, embedding generation, cosine similarity experiment, and StudyBuddy knowledge-base module.
