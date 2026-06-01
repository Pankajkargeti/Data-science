# Project: Student Grade Analyzer
# Objective: Use NumPy arrays to analyze a class's exam scores — compute statistics, find toppers, and flag failures.

import numpy as np

# 1. Generating random integer .....

scores = np.random.randint(0, 101, size=50)

print("Student Scores:")
print(scores)


mean_score = np.mean(scores)
median_score = np.median(scores)
highest_score = np.max(scores)
lowest_score = np.min(scores)
std_dev = np.std(scores)

print("\nMean Score:", mean_score)
print("Median Score:", median_score)
print("Highest Score:", highest_score)
print("Lowest Score:", lowest_score)
print("Standard Deviation:", std_dev)



# Topper students marks
print("\n Topper's marks :" , highest_score)

# failed students.
failed_students = scores[scores < 40]
print("\nFailed students" ,failed_students)

# distinction students
distinction_students = scores[scores > 85]
print("\nstudents with distinction :" ,distinction_students)


# normalized scores
normalized_scores = (scores - np.min(scores)) / (np.max(scores) - np.min(scores))
print("\nNormalized scores:" ,normalized_scores)

# reshaped array
reshaped_scores = scores.reshape(5, 10)

print("\nReshaped scores:" ,reshaped_scores)


# Bonus challenge (weighted final scores)
theory = np.random.randint(0, 101, size=50)
practical = np.random.randint(0, 101, size=50)

final_scores = (0.4 * theory) + (0.6 * practical)

print("\nTheory marks :" ,theory)

print("\nPractical marks: ", practical)

print("Final weighted scores:" ,final_scores)