import re

password = input('Hello! \n Type your password please:')
problems = []
score = 5

if len(password) <= 12:
    print('The password is too short!')
    print('Please use a longer password to protect yourself from brute force attacks!')
    problems.append('Lenght')
if not re.search("[A-Z]", password):
    print('You should use also uppercase characters!')
    problems.append('Uppercase')
if not re.search("[a-z]", password):
    print('You should also use lowercase characters!')
    problems.append('lowercase')
if not re.search("[^a-zA-Z0-9]", password):
    print('It would be good to add a special character!')
    problems.append('special')
if not re.search(r"\d", password):
    print('You should also use numbers!')
    problems.append('digit')

for problem in problems:
    score -= 1

print(f'Score: {score}')
if score <= 4:
    print('The password is insicure! Change it!')
else:
    print('The password is secure!')
