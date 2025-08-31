#Hangman Game
import random

def hangman():

    words = ["python", "computer", "college", "hangman", "program", "freedom", "science", "festival", "sunshine", "mountain", "democracy", "republic", "constitution", "federalism",
    "socialism", "communism", "capitalism", "secularism", "parliament", "senate", "president", "minister",
    "governor", "election", "cabinet", "bureaucracy", "banana", "mango", "orange", "carrot", "grapes",  "freedom", "science", "festival", "sunshine", "mountain", "revolution", "college", "tiger", "elephant", "rabbit", "parrot", "dolphin", "bicameral", "atom", "molecule", "energy", "gravity", "force", "motion", "matter",  "robot", "sensor", "mobile", "satellite", "network", "server", "coding", "binary", "algorithm", "database", "virus", "bacteria", "protein", "muscle", "neuron",
    ]

    word = random.choice(words)
    word_letters = list(word)
    

    guessed_letters = []
    attempts = 6
    guessed_word_complexion = ["_"] * len(word)


    print("Welcome to Hangman game: ")
    print("You have  only 6 attempts to find the word!!")

    print("\nCurrent word: ", " ".join(guessed_word_complexion))
    print("Guessed letters: ", " ".join(guessed_letters))

    while attempts > 0 and "_" in guessed_word_complexion:
        guess = input("Enter a letter: ")

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)
        
        if guess in word_letters:
            print("✅ Correct guess!")
            for i, letter in enumerate(word_letters):
                if letter == guess:
                    guessed_word_complexion[i] = guess

        
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}") 
              
        
        print("Word: ", " ".join(guessed_word_complexion))
        print("Guessed letters: ", guessed_letters)

    if "_" not in guessed_word_complexion:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)


while True:
    hangman()
    choice = input("\nDo you want to play again? (y/n): ").lower()
    if choice != "y":
        print("Thanks for playing! 👋")
        break       