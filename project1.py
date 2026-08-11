

question = [
    "1. What is capital of India?",
    "2. What is the answer of 10+30?",
    "3. India became independent in which year?",
    "4. What is the answer of 20*5?",
    "5. What is the color of a tiger?"
]

options = [
    ["A. Mumbai", "B. Delhi", "C. Gujarat", "D. Kolkata"],
    ["A. 10", "B. 20", "C. 30", "D. 40"],
    ["A. 1956", "B. 1976", "C. 1947", "D. 1919"],
    ["A. 30", "B. 40", "C. 100", "D. 60"],
    ["A. Brown", "B. Black", "C. Pink", "D. Red"]
]

answers = ["B", "D", "C", "C", "A"]

score = 0

print("python quiz")

for i in range(len(question)):
    print("\nQuestion", i + 1)
    print(question[i])

    for option in options[i]:
        print(option)
    user_answer = input("Enter option [A/B/C/D]: ").upper()

    if user_answer == answers[i]:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Correct answer is", answers[i])

print("\nYour score:", score)
if score >= 5:
    print("Excellent")
elif score >= 3:
    print("Good")
else:
    print("Average")

