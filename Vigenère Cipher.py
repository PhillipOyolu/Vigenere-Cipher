message = "txm srom vkda gl lzlgzr qpdb? fepb ejac! ubr imn tapludwy mhfbz cza ruxzal wg zztylktoikqq!"


def Vigenère_Cipher(message, keyword, decode=False):

    deciphered_message = ""
    keyword_index = 0
    
    for character in message:
        if character.isalpha():
            if character.isupper():
                base = ord("A")
            else:
                base = ord("a")
            position = ord(character) - base
            shift = (ord(keyword[keyword_index].lower()) - ord("a"))
            # print(f"{character} + {keyword[keyword_index]} -> shift {shift}")
            if decode:
                new_position = (position + shift) % 26
            else:
                new_position = (position - shift) % 26
            new_char = chr(new_position + base)
            deciphered_message += new_char
            keyword_index = (keyword_index + 1) % len(keyword)
        else:
            deciphered_message += character
            
    return deciphered_message

print(Vigenère_Cipher("barry is the spy", "dog",))