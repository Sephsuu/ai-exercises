import re

text = "While walking through the bustling morning market, I kept noticing people smiling and chatting, creating a welcoming and lively atmosphere. Children were running around, chasing each other, and laughing without caring about anything else. A vendor was singing softly while arranging fresh fruits, and another was offering steaming hot coffee to waiting customers. The aroma of baking bread was spreading through the air, mixing with the scent of sizzling meat cooking nearby. In the middle of the street, a group of musicians was playing instruments, entertaining those passing and inspiring others to start dancing. Despite the constant ringing of phones and buzzing of conversations, there was something calming about the simple joy everyone was sharing. It felt like a never-ending celebration of life, filled with learning, exploring, and appreciating the little things happening around us."

pattern = r"\w*ing\b"

regex = re.findall(pattern, text)


print(regex, len(regex))