#function that returns index of first vowel
def first_vowel_index(word):
    vowels = "aeiouyAEIOUY"
    for i, ch in enumerate(word):
        if ch in vowels:
            return i
    return -1  # no vowel


#function that converts ONE word to Pig Latin
def to_pig_latin(word):
    if not word.isalpha():
        return word
    was_capitalized = word[0].isupper()

    word_lower = word.lower()
    index = first_vowel_index(word_lower)

    if index == 0:
        pig_word = word_lower + "yay"
    # no vowells
    elif index == -1:
        pig_word = word_lower + "ay"
    # move prefix
    else:
        pig_word = word_lower[index:] + word_lower[:index] + "ay"

    # capitalizatio
    if was_capitalized:
        pig_word = pig_word.capitalize()

    return pig_word



def translate_phrase(phrase):
    result = ""
    word = ""

    for ch in phrase:
        if ch.isalpha():
            word += ch                # build word
        else:
            if word:
                result += to_pig_latin(word)
                word = ""
            result += ch              # add punctuation/space


    if word:
        result += to_pig_latin(word)

    return result

def main():
    while True:
        line = input("Enter your word or phrase: ")
        print(translate_phrase(line))
        print() 


main()
