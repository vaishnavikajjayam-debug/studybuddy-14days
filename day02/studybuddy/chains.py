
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
