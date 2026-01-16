guesses_left=8
word = "foxy"
guessed_letters=[]
guessed_word = ["_"]*len(word)
play=True
while play == True:
    print (guessed_word)
    guess = input("skriv boktav ") # blir sträng
    guesses_left -= 1
    print ("du har", guesses_left, "gisningar kvar")
    if guess in word:
        guess.join(guessed_letters)
        rguessed_letters = [x for _,x in sorted(zip((list(word.strip())),guessed_letters))]
        print (rguessed_letters)
