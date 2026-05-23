word=input('Enter a word:')
while word.lower()!='exit':
    if len(word)>5:
        print('The word is long.')
    else:
        print('The word is short.')
    word=input('Enter a word(type exit to quit):')
print('Exiting the program...')
