import re

# get all words atarting with a,e,i,o,u and must me 5 long below
text = "Artificial intelligence and automation are advancing at an astonishing rate, influencing almost all aspects of our daily lives. From autonomous vehicles navigating urban avenues to algorithms analyzing astronomical amounts of data, the applications are abundant. Academic researchers are actively exploring adaptive approaches to enhance accessibility and address arising challenges. Although automation offers amazing advantages, anxieties about its impact on employment, accountability, and authenticity continue to appear. Amidst all this, awareness and adaptability are absolutely essential for achieving a balanced and advantageous future."

def get_vowel_words_below_5_char(text, words = []):
    pattern = r"\ba\w*"
    found_words = re.findall(pattern, text)
    return found_words
print(get_vowel_words_below_5_char(text))