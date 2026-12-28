# Day 8 – Load Your Documents and Summarise Them

## Objective

Learn how to load PDF, text, and web documents using LangChain and summarise them using Stuff and Map-Reduce techniques.

## 1. Document Loading

I collected Python learning material and tested three document sources:

|               Source             |     Loader    | Documents loaded |
|----------------------------------|---------------|------------------|
|        Python Tutorial PDF       |  PyPDFLoader  |     155 pages    |
|      Python notes text file      |   TextLoader  |     1 document   |
| Official Python tutorial webpage |  WebBaseLoader|     1 document   |

I also created `studybuddy/loaders.py` with a `load_all(folder)` function to load all PDF and text files from a folder.

Total documents loaded from `data/`: 156.

## 2. Stuff Summarisation

I used `summarise_chain` to summarise the official Python tutorial webpage.

- Source: https://docs.python.org/3/tutorial/introduction.html
- Content length: 18,929 characters
- Documents loaded: 1
- Summarisation time: 2.79 seconds

The summary covered Python variables, arithmetic, strings, lists, indexing, slicing, and loops.

## 3. Map-Reduce Summarisation

I tested Map-Reduce on the first five pages of the Python Tutorial PDF.

- Source: `data/python_tutorial.pdf`
- Pages processed: 5
- Summarisation time: 16.58 seconds

The process split the document into chunks, summarised each chunk (Map), and combined those summaries into a final summary (Reduce).

Note: Processing the complete 155-page PDF exceeded the Groq API token-per-minute limit. Therefore, I used the first five pages for the successful demonstration.

## 4. Stuff vs Map-Reduce Comparison

|     Feature         |           Stuff           |      Map-Reduce          |
|---------------------|---------------------------|--------------------------|
|      Processing     | Entire text in one prompt | Splits text into chunks  |
|       Best for      |      Short documents      |      Long documents      |
| Number of LLM calls |        Usually one        |         Multiple         |
|   Speed in my test  |        2.79 seconds       |       16.58 seconds      |
|   Main advantage    |      Simple and fast      | Handles larger documents |

The tests used different source documents and input sizes, so the timings are illustrative rather than a controlled speed comparison.

## 5. StudyBuddy Integration

I updated the StudyBuddy application with a **Summarise my notes** button.

The application:
- Loads documents from the `data/` folder.
- Selects `python_notes.txt` for the current app summarisation test.
- Uses the Map-Reduce summarisation chain.
- Displays the generated summary in Streamlit.

I also verified that the existing Explain, Flashcards, and Chat features continue to work.

## 6. Key Learnings

1. LangChain Document objects contain `page_content` and `metadata`.
2. Different document types need appropriate loaders.
3. Stuff is useful for short documents.
4. Map-Reduce is useful for longer documents.
5. Long documents can require many API calls and may encounter rate limits.
6. Prompt size and context windows are important when working with LLMs.

## Conclusion

Day 8 helped me understand document loading and AI-powered summarisation. I successfully integrated document summarisation into StudyBuddy and tested both Stuff and Map-Reduce approaches.