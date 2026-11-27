import re

text = r"My Phone number is 123-456-789"
pattern = r"\d{3}"

new_text = re.sub(pattern, "X", text)

print(new_text)