# using a dictionary to check the amount of characters in a string
user_string = input('Enter your string:\n')
occuring_character = input('Enter your character to check:\n')

test_string = 'the quick brown fox jumps over the lazy dog'

def buildDictionary(input_string: str) -> dict:
    character_list = {}
    # builds a dictionary of the characters
    for character in input_string:
        # checks if character is a key in the dictionary
        if character in character_list:
            # stores an increment of the value at the key then updates it
            character_count = character_list.get(character) + 1
            character_list.update({character: character_count})
        else:
            # if character isnt in dictionary yet, adds it as a key with a default value of 1
            character_list.update({character: 1})
    
    return character_list

user_string_dictionary = buildDictionary(user_string)
# print(user_string_dictionary)

occurence_number = user_string_dictionary.get(occuring_character)

print('"' + occuring_character + '"' 'appeared', occurence_number, 'times.')