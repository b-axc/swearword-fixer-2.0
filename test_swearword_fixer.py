"""
Fix Four Letter Word
by Xander Walton
"""

# declare user input
user_input = ""

def swearword_fixer():
    # get word
    user_input = input("Please enter a four letter word: \n")
    user_input = user_input.strip()
    # replace vowels with symbols
    user_input = user_input.replace("a", "@").replace("A", "@")
    user_input = user_input.replace("e", "#").replace("E", "#")
    user_input = user_input.replace("i", "!").replace("I", "!")
    user_input = user_input.replace("o", "*").replace("O", "*")
    user_input = user_input.replace("u", "^").replace("U", "^")
    # check if word is four characters long
    if len(user_input.replace(" ", "")) != 4:
        print("Only enter a word that is four letters long.")
        swearword_fixer()   
    else:
        print(user_input)   

swearword_fixer()
