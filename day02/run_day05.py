from studybuddy.chains import make_flashcards, make_quiz


# Choose a topic
topic = "Prompt Templates and LCEL"


# STEP 1: Generate flashcards
print("\n" + "=" * 60)
print("DAY 5: STUDYBUDDY FLASHCARDS")
print("=" * 60)

flashcard_set = make_flashcards(topic)

print(f"\nTopic: {flashcard_set.topic}")
print("\nFLASHCARDS:")

for number, card in enumerate(flashcard_set.cards, start=1):
    print(f"\nCard {number}")
    print("Q:", card.question)
    print("A:", card.answer)


# STEP 2: Generate quiz questions
print("\n" + "=" * 60)
print("DAY 5: TERMINAL QUIZ")
print("=" * 60)

quiz = make_quiz(topic)

# Validate the generated quiz before displaying it
if len(quiz.questions) != 3:
    raise ValueError("The quiz must contain exactly 3 questions.")

for question in quiz.questions:
    if len(question.options) != 4:
        raise ValueError("Each question must have exactly 4 options.")

    if not 0 <= question.correct_index <= 3:
        raise ValueError("Correct answer index must be between 0 and 3.")


# STEP 3: Conduct the quiz
score = 0

for number, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {number}: {question.question}")

    for index, option in enumerate(question.options, start=1):
        print(f"  {index}. {option}")

    while True:
        try:
            answer = int(input("Your answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    if answer - 1 == question.correct_index:
        print("Correct!")
        score += 1
    else:
        correct_answer = question.options[question.correct_index]
        print("Incorrect!")
        print("Correct answer:", correct_answer)


# STEP 4: Display final score
print("\n" + "=" * 60)
print(f"YOUR FINAL SCORE: {score}/3")
print("=" * 60)