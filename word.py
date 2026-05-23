def main():
    
    word = input("Enter a word: ")
    size = int(input("Enter a number: "))

    
    for i in range(size):
        for j in range(size):
            
            if j == size - 1 - i:
                
                print(word, end=' ')
            else:
                print('-', end=' ')
        print()  



main()
