text = """
My name is Rahul
My email id is rahul@example.com
Contact number is 9876543210
My alternate number is 9123456789"""

text = "Call at me on 9876543210 or 9123456789"
numbers = []
for word in text.split():
    if word.isdigit():
        numbers.append(word)
print(numbers)  
print("----------------------------------------------------\n")


import re
text = "My contact number is 9876543210"
result = re.findall(r'\d+', text)
print(result)
print("----------------------------------------------------\n")


import re
print("Basic character matching:")
text = "Python is powerful."
print(re.findall("Python", text))
print(re.findall("power", text))
print("----------------------------------------------------\n")


print("Understanding repetition operators:")
text = "a aa aaa aaa b ab abb abbb"
print(re.findall(r'a*', text))
print(re.findall(r'a+', text))
print(re.findall(r'a?', text))
print(re.findall(r'a{2}', text))
print(re.findall(r'a{2,3}', text))
print("----------------------------------------------------\n")


print("Using character classes:")
text = "PyThon123 Java456 C++"
print(re.findall(r'[A-Z]', text))
print(re.findall(r'[0-9]', text))
print(re.findall(r'[A-Za-z]', text))
print(re.findall(r'[^A-Za-z0-9]', text))
print("----------------------------------------------------\n")



print("Grouping and alternation:")
text = "I like Python and Java"
pattern1= r'Java|Python'
pattern2 = r'Python|Java|'
print(re.findall(pattern1, text))
print(re.findall(pattern2, text))
print("----------------------------------------------------\n")



print("Grouping example:")
text = "2025-12-16"
pattern = r'(\d{4})-(\d{2})-(\d{2})'
result = re.search(pattern, text)
if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))
print("----------------------------------------------------\n")



print("Common Patterns and Techniques:")
print("Technique1 : Word Boundaries")
text = "Cat category scatter cat"
print(re.findall(r'\bcat\b', text))
print("----------------------------------------------------\n")


print("Technique2 : Greedy vs Non-Greedy Matching")
text = "<p>Hello</p></p>zworld</p>"
print(re.findall(r'<.*>', text))
print(re.findall(r'<.*?>', text))   
print("----------------------------------------------------\n")

print("Technique3 : Case Insensitive Matching")
text = "Python PYTHON python"
print(re.findall(r'python', text))
print(re.findall(r'python', text, re.IGNORECASE))
print("----------------------------------------------------\n")


text = "Python is easy. Python is powerful."
#search
result = re.search(r'Python', text)
#Find all
print(re.findall(r'Python', text))
#Replace
print(re.sub(r'Python', 'Java', text))
#split
print(re.split(r'\s+', text))
print("----------------------------------------------------\n")


text = """
100 USD
200 USD
300 USD
"""


print("Positive Lookahead:")
import re
text = "100 USD, 200 INR, 300 USD, 400 INR"
pattern1 = r'\d+(?= USD)'
print(re.findall(pattern1, text))
pattern2 = r'\d+(?= INR)'
print(re.findall(pattern2, text))
print("----------------------------------------------------\n")



print("Negative Lookahead:")
import re
text = "100 USD, 200 INR, 300 USD, 400 INR"
pattern1 = r'\d+(?! USD)'
print(re.findall(pattern1, text))
pattern2 = r'\d+(?! INR)'
print(re.findall(pattern2, text))
pattern3 = r"\b\d+\b(?! USD)"
print(re.findall(pattern3, text))



print("Positive Lookbehind:")
text = "Price is $100, $300 and $250"
pattern = r'(?<=\$)\d+'
print(re.findall(pattern, text))
print("----------------------------------------------------\n")


print("Negative Lookbehind:")
text = "$100 200 $300 400"
pattern = r'\b(?<!\$)\d+\b'
print(re.findall(pattern, text))
print("----------------------------------------------------\n")


import re
text = """
Contact : 8698242751
Contact : +91 8698242751
Contact : 8698242751"""
pattern = r"\b(?:\+91[\S-]?)?[6-9]\d{9}\b"
print(re.findall(pattern, text))
print("----------------------------------------------------\n")



text = """
Meeting date : 16-12-2025
Joining date : 01/01/2020
Birth date : 31.12.1995"""
pattern = r"\b\d{2}[-/]\d{2}[-/]\d{4}\b"
dates = re.findall(pattern, text)
print(dates)
print("----------------------------------------------------\n")


text = """
Class starts at 09:30 AM
Meeting is at 14:45
Lunch is at 01:15 PM"""
pattern = r"\b(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[APap][Mm])?\b"
times = re.findall(pattern, text)
print(times)
print("----------------------------------------------------\n")