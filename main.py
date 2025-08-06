import random
from hangman_word import word_list
from hangman_art import stages, logo


lives = 6

print(logo)

chosen_word = random.choice(word_list)
print(chosen_word)

place_holder = ""
word_length = len(chosen_word)
for position in range(word_length):
    place_holder += "_"
print("Word to guess: " + place_holder)


game_over = False
correct_letter = []
while not game_over:

    print(f"**************************{lives}/6 LIVES LEFT***************************")
    guess = input("Guess a letter: ").lower()

    if guess in correct_letter:
        print(f"You've already guessed: {guess}")

    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += guess
            correct_letter.append(guess)
        elif letter in correct_letter:
            display += letter
        else:
            display += "_"
    print(display)

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, That's not in the word. You loss a life.")
        if lives == 0:

            print(F"************************IT WAS {chosen_word}! YOU LOSE*************************")
            game_over = True
            print("You Lose!")

    if "_" not in display:
        game_over = True
        print("*************************************YOU WIN****************************************")


    print(stages[lives])


