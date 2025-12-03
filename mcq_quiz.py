#!/usr/bin/env python3
"""
MCQ Quiz for Concept of Screening Test
"""

questions = [
    {
        "question": "What is the primary purpose of screening tests?",
        "options": ["A) To diagnose existing diseases", "B) To detect diseases in asymptomatic individuals", "C) To treat advanced diseases", "D) To monitor treatment progress"],
        "answer": "B"
    },
    {
        "question": "According to Wilson and Jungner, how many criteria should be met for a screening program?",
        "options": ["A) 5", "B) 7", "C) 10", "D) 12"],
        "answer": "C"
    },
    {
        "question": "What does 'sensitivity' of a screening test measure?",
        "options": ["A) Ability to correctly identify healthy people", "B) Ability to correctly identify sick people", "C) Cost-effectiveness of the test", "D) Speed of obtaining results"],
        "answer": "B"
    },
    {
        "question": "Which type of screening targets high-risk groups rather than the entire population?",
        "options": ["A) Mass screening", "B) Selective screening", "C) Multiphasic screening", "D) Opportunistic screening"],
        "answer": "B"
    },
    {
        "question": "What is a major ethical concern in screening programs?",
        "options": ["A) High cost", "B) Overdiagnosis and overtreatment", "C) Test complexity", "D) Long waiting times"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    total = len(questions)

    print("Concept of Screening Test MCQ Quiz")
    print("=" * 40)

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q['options']:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}")

    print(f"\nQuiz Complete! Your score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent! You have a strong understanding of screening concepts.")
    elif percentage >= 60:
        print("Good job! Review the material for better understanding.")
    else:
        print("You may need to study more. Refer to the chapters and handouts.")

if __name__ == "__main__":
    run_quiz()