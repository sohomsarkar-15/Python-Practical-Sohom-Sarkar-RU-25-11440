
# Name: Sohom Sarkar
# Roll No: RU-25-11440
# Unit: 1
# Question: 1.2

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = paragraph.count(".") + paragraph.count("!") + paragraph.count("?")

print("\n===== TEXT FORENSICS REPORT =====")
print("Total Words:", len(words))
print("Total Sentences:", sentences)

# Character breakdown
uppercase = sum(1 for ch in paragraph if ch.isupper())
lowercase = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(1 for ch in paragraph if not ch.isalnum() and not ch.isspace())

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome Words:")
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked Preview:")
if "@" in paragraph:
    email = paragraph.split()[0]
    if "@" in email:
        name, domain = email.split("@", 1)
        masked = name[:2] + "*" * max(0, len(name) - 2) + "@" + domain
        print(masked)
    else:
        print("No valid email found")
else:
    print("No email found")

# Password security audit
score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n===== PASSWORD AUDIT =====")
print("Password Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
