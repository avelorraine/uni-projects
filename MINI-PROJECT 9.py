total = 1200
score = 0

# Prompt for Vocareum assignment grades
print('What is your grade for Vocareum assignments 1-4?')
score += int(input())
print('What is your grade for Vocareum assignments 5-8?')
score += int(input())
print('What is your grade for Vocareum assignments 9-12?')
score += int(input())
print('What is your grade for Vocareum assignments 13-16?')
score += int(input())
print('What is your grade for Vocareum assignments 17-20?')
score += int(input())
print('What is your grade for Vocareum assignments 21-24?')
score += int(input())
print('What is your grade for Vocareum assignments 25-28?')
score += int(input())
print('What is your grade for Vocareum assignments 29-32?')
score += int(input())
print('What is your grade for Vocareum assignments 33-36?')
score += int(input())
print('What is your grade for Vocareum assignments 37-40?')
score += int(input())
print('What is your grade for Vocareum assignments 41-44?')
score += int(input())
print('What is your grade for Vocareum assignments 45-48?')
score += int(input())
print('What is your grade for Vocareum assignments 49-50?')
score += int(input())

# Prompt for quiz grades
for i in range(1, 11):
    print(f'What is your grade for quiz {i}?')
    score += int(input())

# Prompt for hand trace grades
for i in range(1, 11):
    print(f'What is your grade for hand trace {i}?')
    score += int(input())

# Prompt for mini-project grades
for i in range(1, 11):
    print(f'What is your grade for mini-project {i}?')
    score += int(input())

# Prompt for test scores
for i in range(1, 4):
    print(f'What was your score on test {i}?')
    score += int(input())

# Calculate percentage grade
percent_grade = (score / total) * 100

# Determine letter grade based on percentage grade
letter_grade = ''
if percent_grade >= 90:
    letter_grade = 'A'
elif percent_grade >= 80:
    letter_grade = 'B'
elif percent_grade >= 70:
    letter_grade = 'C'
elif percent_grade >= 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'

# Output the results
print('\nCALCULATING YOUR SEMESTER GRADE...')
print(f'Total points earned: {score}')
print(f'Total possible points: {total}')
print(f'Percent grade: {percent_grade:.2f}')
print(f'You earned a(n) {letter_grade}!')
