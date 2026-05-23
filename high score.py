HIGH_SCORE=95
test1=int(input('Enter the score for test 1: '))
test2=int(input('Enter the score for test 2: '))
test3=int(input('Enter the score for test3: '))
average=(test1+test2+test3)/3
print(f'The average is {average}')
if average>HIGH_SCORE:
    print('Congragulations!')
    print('That is great average!')
    
