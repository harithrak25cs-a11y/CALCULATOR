
print("================================")
print("       PYTHON QUIZ GAME")
print("================================")

name = input("Enter your name: ")

questions = [
    {
        "question": "1. Which language is used for AI?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Which function displays output?",
        "options": ["A. input()", "B. print()", "C. type()", "D. int()"],
        "answer": "B"
    },
    {
        "question": "3. Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. List"],
        "answer": "C"
    },
    {
        "question": "4. Which symbol is used for comments?",
        "options": ["A. //", "B. #", "C. @", "D. &"],
        "answer": "B"
    },
    {
        "question": "5. Which loop repeats while a condition is true?",
        "options": ["A. for", "B. if", "C. while", "D. break"],
        "answer": "C"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    choice = input("Enter your answer (A/B/C/D): ").upper()

    if choice == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])

print("\n================================")
print("           QUIZ RESULT")
print("================================")
print("Student Name:", name)
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)
print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent performance!")
elif percentage >= 50:
    print("Good performance!")
else:
    print("Keep Practicing!")

print("Thank you for playing!")
