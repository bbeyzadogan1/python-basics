A_score=95
B_score=80
C_score=65
D_score=50
while True: #i added this in here the teacher did not show this yet.
    score=(int(input('Enter your test score: ')))
    if score>A_score:
        print('Your score is A.')
    elif score>B_score:
        print('Your score is B.')
    elif score>C_score:
        print('Your score is C.')
    elif score>D_score:
        print('Your score is D.')
    else:
        print('Your grade is F.')
