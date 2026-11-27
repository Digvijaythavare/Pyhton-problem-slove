import re 

text = "The rain in Spain"
pattern = "ai"

matches = re.findall(pattern, text)

print(matches)  # Output: ['ai', 'ai']