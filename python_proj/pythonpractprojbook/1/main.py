import random

NUM_DIGITS = 4
MAX_GUESSES = 15

def main():
    print('''Bagels, is a deducive logic game. By Al Sweigart.
    I am thinking of a {}-digit number with no repeated digits.
    Try to guess what that is. Here are some clues:
    When I say:     What I mean is:
        Pico            One digit is correct but in the wrong position
        Fermi           One digit is correct but in the right position
        Bagels          No digit is correct.

    For example if the secrect number is 248  and your guess was 843, the clue will be Fermi Pico.'''.format(NUM_DIGITS))

    while True: #Main game loop
        # This stores the secret number user needs to guess.
        secretNum = getSecretnum()
        print("I have thought up a number")
        print(" You have {}-guesses to get it".format(MAX_GUESSES))

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess= ""
            #keep looping until they give us a valid guess:
            while len(guess)!= NUM_DIGITS or not guess.isdecimal():
                print("Guess #{}:".format(numGuesses))
                guess = input("> ")
                #correction 1: the guess should always be a number with NUM_DIGITS digits length.
                # if len(guess)!= NUM_DIGITS or not guess.isdecimal():
                #     print("Your guess must be a {}-digit number.".format(NUM_DIGITS))

            clues = getClues(guess, secretNum)
            print(clues)
            numGuesses+=1

            if guess==secretNum:
                break # they are correct break out of this loop
            
            if numGuesses > MAX_GUESSES:
                print("You have ran out of your no of guesses")
                print("the correct answer was {}.".format(secretNum))
        #Ask player if they want to play again
        print("Do you want to play the game again (yes or no)?")
        if not input("> ").lower().startswith('y'):
            break
    print("THANKS FOR PLAYING!!!!")

def getSecretnum():
    """ Returns a secret number string made up of NUM_DIGITS unique random digits. """
    numbers=list('0123456789')
    random.shuffle(numbers)

    #Get the first NUM_DIGITS in the list of secret number:
    secretNum=""
    for i in range(NUM_DIGITS):
        secretNum+=str(numbers[i])
    return secretNum

def getClues(guess, secretNum):
    """Returns  a string  with pico, fermi bagel clues  for a guess 
    and secret number pair"""
    if guess == secretNum:
        return "YOU GOT IT CONGRATS"

    clues =  []

    for i in range(len(guess)):
        if guess[i] == secretNum[i]:
            # A  correct digit is in its right place
            clues.append("FERMI")
        elif guess[i] in secretNum:
            #A correct diigt is in its place
            clues.append("PICO")
    if len(clues) == 0:
        return "BAGELS" #there are no correct digits at all
    else:
        #Sort the clues  into alphabetical order so their original order doesnt give 
        #their inofrmation away
        clues.sort()
        #make an single string from the list of string clues
        return " ".join(clues)


#if main program  is run (instead of being imported), run the game:
if __name__=="__main__":
    main()

