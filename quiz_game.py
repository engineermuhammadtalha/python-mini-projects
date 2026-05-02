# quiz game
questions = ("how many elements are in the periodic table?",
             "which animal lays the largest eggs?",
             "what is the abundant gas in earths atmosphere?",
             "how many bones are in the human body?",
             "which planet in solar system is the hottest?",)
options = (("a. 108", "b. 118", "c. 128", "d. 138"),
           ("a. ostrich", "b. whale", "c. elephant", "d. crocodile"),
           ("a. oxygen", "b. hydrogen", "c. nitrogen", "d.  carbon dioxide"),
           ("a. 206", "b. 201", "c. 210", "d. 199"),
           ("a. venus", "b. mercury", "c. mars", "d. jupiter"),)
answers = ("b", "a", "c", "a", "a")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter (a, b, c, or d): ").lower()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("correct!")
    else:
        print("wrong!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

score = int(score / len(questions) * 100)
print(f"your score is :{score}%")