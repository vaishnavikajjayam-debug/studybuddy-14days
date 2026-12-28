from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# Get the language model
llm = get_llm()


# STEP 1: Explain a topic at the learner's level
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain artificial intelligence and large language model concepts "
"to a {level} learner in under 120 words."
    ),
    (
        "human",
        "Explain {topic} in the context of artificial intelligence and large language models."
    ),
])

# Build the explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Convert the explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

# Build the complete study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

# DAY 5: Generate structured flashcards
def make_flashcards(topic: str):
    flashcard_maker = llm.with_structured_output(FlashcardSet)

    prompt = (
        f"Create exactly five beginner-friendly flashcards about {topic}. "
        "Each card must have a clear question and a concise, accurate answer. "
        "Ensure all cards are distinct and focus on important concepts."
    )

    result = flashcard_maker.invoke(prompt)
    return result


# DAY 5: Generate structured quiz questions
def make_quiz(topic: str):
    quiz_maker = llm.with_structured_output(QuizSet)

    prompt = (
        f"Create exactly three beginner-friendly multiple-choice questions about {topic}. "
        "Each question must have exactly four distinct options and exactly one correct answer. "
        "Set correct_index to the zero-based index of the correct option (0, 1, 2, or 3). "
        "Ensure the correct answer is actually correct."
    )

    result = quiz_maker.invoke(prompt)
    return result

# DAY 8: Summarise a document
summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful study assistant.

    Summarise the following document in simple language
    for a beginner learning Python.

    Include:
    - Main ideas
    - Important concepts
    - Key takeaways

    Keep the summary clear and concise.

    Document:
    {text}
    """
)

# Build the summarisation chain
summarise_chain = summarise_prompt | llm | StrOutputParser()

# DAY 8: Map-Reduce summarisation
from langchain_text_splitters import RecursiveCharacterTextSplitter


def map_reduce_summary(documents):

    # Combine document contents
    full_text = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Split the text into manageable chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=6000,
        chunk_overlap=300
    )

    chunks = text_splitter.split_text(full_text)

    # MAP: Summarise each chunk
    chunk_summaries = summarise_chain.batch(
        [{"text": chunk} for chunk in chunks]
    )

    # REDUCE: Combine chunk summaries
    combined_text = "\n\n".join(chunk_summaries)

    final_summary = summarise_chain.invoke(
        {"text": combined_text}
    )

    return final_summary