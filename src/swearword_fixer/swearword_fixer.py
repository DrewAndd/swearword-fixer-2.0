# configurations
needed_characters = 4
censored_characters = [
    {
        "character": "a",
        "replacement": "@"
    },
    {
        "character": "e",
        "replacement": "#"
    },
    {
        "character": "i",
        "replacement": "!"
    },
    {
        "character": "o",
        "replacement": "*"
    },
    {
        "character": "u",
        "replacement": "^"
    }
]

# introduction
print("The Swearword Fixer!")
print(f"We censor every {needed_characters} letter word, even if it isn't a swear")

# copied from Inventory Management Project, clears terminal
import os
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

# function that censors the word
def swearword_fixer(word):
    clear_terminal()

    character_count = 0

    for character in word:
        if character != " ":
            character_count += 1

    if character_count != needed_characters:
        print(f"That word doesn't have {needed_characters} letters!")
        return word

    new_word = ""

    for character in word.strip():
        lower_character = character.lower()

        found = False
        for censor in censored_characters:
            found = lower_character == censor["character"]
            if found:
                new_word += censor["replacement"]
                break
        if not found:
            new_word += character

    return new_word

# word loop, stops after exit
while True:
    print("\nEnter your word: ")

    old_word = input()
    if old_word.lower() == "exit":
        print("Goodbye!")
        break

    new_word = swearword_fixer(old_word)
    print("Your new word: " + new_word)
    