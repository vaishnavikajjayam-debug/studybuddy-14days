
from pydantic import BaseModel, Field


# STEP 1: Define one flashcard
class Flashcard(BaseModel):
    question: str = Field(
        description="A short question about the topic."
    )
    answer: str = Field(
        description="A clear, one-line answer."
    )


# STEP 2: Define a set of five flashcards
class FlashcardSet(BaseModel):
    topic: str = Field(
        description="The topic covered by the flashcards."
    )
    cards: list[Flashcard] = Field(
        description="Exactly five beginner-friendly flashcards.",
        min_length=5,
        max_length=5
    )


# STEP 3: Define one quiz question
class QuizQuestion(BaseModel):
    question: str = Field(
        description="A clear multiple-choice question."
    )
    options: list[str] = Field(
        description="Exactly four answer options.",
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(
        description="Zero-based index of the correct option (0, 1, 2, or 3).",
        ge=0,
        le=3
    )

# STEP 4: Define a set of three quiz questions
class QuizSet(BaseModel):
    topic: str = Field(
        description="The topic covered by the quiz."
    )
    questions: list[QuizQuestion] = Field(
        description="Exactly three multiple-choice questions.",
        min_length=3,
        max_length=3
    )