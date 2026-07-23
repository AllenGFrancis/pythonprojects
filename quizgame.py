questions = ("How many elements are there in periodic table?",
             "Which elements has the atomic number 22?",
             "What is the atomic number of Argon?",
             "What is the electronic configuration of Sodium?",
             "What is the Latin name of Silver and Gold")

options = (("A. 112","B 114","C 118"),
           ("A. Argon","B Titanium","C Neon"),
           ("A. 10","B 18","C 20"),
           ("A. 2,8,1","B 2,8,8","C 2,8,8,1"),
           ("A. Natrium and kalium","B Aurum and Argentum","C Aurum and Hydrargyrum"))

answers = ("C","B","B","A","B")
guesses = []

score = 0
question_num = 0

for question in questions:
    print("".center(15,"-"))
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        print("Correct Answer: ")
        score+=1
    else:
        print("Incorrect Answer: ")
        print(f"The correct Answer is {answers[question_num]}")
    question_num+=1

print(f"The Final score that you have attained is {score}")