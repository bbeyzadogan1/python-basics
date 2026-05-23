number=int(input('Enter a positive integer: '))
if number<0:
    print('Please enter a positive integer. ')
else:
    factorial=1
    i=1
    while i <= number:
        factorial*= i
        i+=1
    print(f'The factorial of {number} is {factorial}')
    
