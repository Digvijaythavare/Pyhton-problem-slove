import re

patterns = r"Hello"
text = "Hello, welcome to the world of Python programming. Hello again!"

matches = re.search(patterns, text)


if matches:
    print("Match found: ", matches.group())
else:
    print("No match found.")    
