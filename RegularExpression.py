import re

text = "My name is Srinivasan Sakthivel and Srinivasan Sakthivel phone number is 72-99-19-20-99"
pattern = "Srinivasan"
print(re.search(pattern, text))
match = re.search(pattern, text)
print(match.start())
print(match.end())
print(match.span())

print(re.findall(pattern, text))
for t in re.finditer(pattern,text):
    print(t)
    print(t.group())

# phone_number = re.search(r'\d\d-\d\d-\d\d-\d\d-\d\d', text)
phone_number = re.search(r'\d{2}-\d{2}-\d{2}-\d\d-\d\S', text)
print(phone_number)
print(phone_number.group())
phone_pattern = re.compile(r'/d/d-/d/d-/d/d-/d/d-/d/d')
result = re.search(phone_pattern, text)
# print(result.group())
print(re.findall(r'[^\d]+', 'There are 3 numbers 34 inside 5 this sentence'))
