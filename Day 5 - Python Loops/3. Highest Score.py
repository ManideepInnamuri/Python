student_Scores=[87,56,76,51,66,81,199,132,43,62]

# Using max function
print(max(student_Scores))

# Manual

maxScore=student_Scores[0]
for score in student_Scores:
    if score>maxScore:
        maxScore=score
print(maxScore)
    