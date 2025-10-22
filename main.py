# task 1
sentence = "Emma-is-a-data-scientist"
a = sentence.split("-")
for i in a:
    print(i)

# task 1
sentence = "Emma-is-a-data-scientist"
word = ""
for i in sentence:
    if i != "-":
        word = word + i
    else:
        print(word)
        word = ""
print(word)

# task 2
str1 = "Python"
reversed_str = str1[::-1]
print(reversed_str)

# task 2
str1 = "Python"
reversed_str = ""

for i in str1:
    reversed_str = i + reversed_str 

print(reversed_str)

# task 3
a = "Hello world"
count = 0
vowels = "aeiouAEIOU"

for i in a:
    if i.isalpha() and i not in vowels:
        count += 1
print(count)

# task 4
text = "Python is awesome"
no_spaces = text.replace(" ", "")
print(no_spaces)

# task 5
password = input("Password: ")

if len(password) >= 8 and ("!" in password or "@" in password or "#" in password or "$" in password or "%" in password or "^" in password or "&" in password or "*" in password):
    print("Password is strong")
else:
    print("Password is not strong")

# task 5
password = input("Password: ")

special_chars = "!@#$%^&*"

if len(password) >= 8 and any(char in special_chars for char in password):
    print("Password is strong")
else:
#     print("Password is not strong")

