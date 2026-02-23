import re


def is_upper(char):
    if str(char) == str(char).upper():
        return True
    else:
        return False


def capitalize_first_Character(word):
    result = ""
    for idx, value in enumerate(word):
        if idx == 0:
            result = result + "" + str(value).upper()
        else:
            result = result + "" + value
    return result


def to_camel_case(text):
    splittedTextArr = re.split(r'[_-]', text)
    result = ""

    for idx, word in enumerate(splittedTextArr):
        # if idx == 0 and not is_upper(word[idx]):
        if idx == 0:
            result = result + "" + word
       # elif idx == 0 and not is_upper(word[idx]):

        else:
            result = result + "" + capitalize_first_Character(word)
    return result


print(to_camel_case("the-stealth-warrior"))
print(to_camel_case("The_Stealth_Warrior"))
print(to_camel_case("the-stealth-warrior"))
