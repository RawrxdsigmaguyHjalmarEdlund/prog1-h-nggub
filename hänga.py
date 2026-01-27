guesses_left=10
word = input("skriv ordet som din kompis ska gissa ")
wordlist = list(word)
import os
os.system("cls")
guessed_letters=[]
guessed_word = ["_"]*len(word)
play=True
while play == True:
    print (guessed_word)
    guess = input("skriv boktav ") 
    if guess in word:
        for bokstav in range(len(word)):
            if word[bokstav] == guess:
                guessed_word[bokstav] = guess
            print ("du har", guesses_left, "gisningar kvar")
    else:
        guesses_left -= 1
        print ("du har", guesses_left, "gisningar kvar")
    if guesses_left <=0:
        print ("Haha du blev hängd")
        play=False
    if guessed_word == wordlist:
        print("du vann woo hoo")
        play=False
