quiz_scores = []

for number in range (1, 6):
    score = float(input(f"Enter score for quiz {number}: "))
    quiz_scores.append(score)

quiz_scores.sort()

highest_score = quiz_scores[-1]
lowest_score = quiz_scores[0]
average_score = round(sum(quiz_scores) / len(quiz_scores), 1)

print("\nSorted quiz scores:", quiz_scores)
print("Highest score:", highest_score)
print("Lowest score:", lowest_score)
print("Average score:", average_score)
