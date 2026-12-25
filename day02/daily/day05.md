## Day 5 - Structured Output: Flashcards and Quizzes



#### **What I built**



1\. Created a Flashcard model with question and answer fields.

2\. Created a FlashcardSet model containing exactly five flashcards.

3\. Created a QuizQuestion model with four options and a correct answer index.

4\. Created a QuizSet model containing exactly three questions.

5\. Added make\_flashcards() and make\_quiz() functions to chains.py.

6\. Built a terminal quiz with answer validation and score calculation.



#### **Test results**



\- Topic: Prompt Templates and LCEL

\- Flashcards generated: 5

\- Quiz questions generated: 3

\- Options per question: 4

\- Final quiz score: 2/3

\- Invalid user input was successfully rejected.



#### **Model output observation**



One generated question asked which symbol is used to

concatenate two prompt components in LCEL.



The model selected "+" as the correct answer.



This question was ambiguous:

\- "|" composes runnable components into an LCEL chain.

\- "+" can combine prompt templates.



This demonstrated that structured output ensures the expected

data format but does not guarantee that questions are precise

or answers are factually reliable.





### &#x20; **Actual Terminal Experiment**



#### **Generated Flashcards**



1\. What is a prompt template in language model workflows?

&#x20;  - A reusable string with placeholders filled with variables.



2\. How do you insert variables into a prompt template?

&#x20;  - Using curly braces like {variable\_name}.



3\. What does LCEL stand for and what is its purpose?

&#x20;  - LangChain Expression Language; it lets you compose chains, prompts, and logic declaratively.



4\. How does LCEL simplify chaining multiple prompts?

&#x20;  - It allows the output of one prompt to become the input of another.



5\. Why use a prompt template instead of hard-coding the prompt?

&#x20;  - Templates promote reuse, reduce errors, and make customization easier.



#### **Generated Quiz Results**



\*\*Question 1:\*\* Correct answer: Option 2  

\*\*Question 2:\*\* Incorrect answer. Model provided "+" as the correct answer.  

\*\*Question 3:\*\* Correct answer: Option 3  



\*\*Final Score: 2/3\*\*



#### **Observation**



The second question was ambiguous because `|` composes runnable components into an LCEL chain, while `+` can combine prompt templates.



This experiment taught me that structured output guarantees the expected format, but not necessarily factual accuracy.



#### **Key takeaway**



Structured output makes AI responses easier to validate and

use in applications, but human review is still important.

