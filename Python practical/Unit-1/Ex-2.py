
text = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

# Word and Sentence Count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n===== TEXT FORENSICS REPORT =====")

print("Word Count:", len(words))
print("Sentence Count:", sentences)

# Character Breakdown

upper = 0
lower = 0
digits = 0
special = 0
spaces = 0

for ch in text:

    if ch.isupper():
        upper += 1

    elif ch.islower():
        lower += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome Words

print("\n===== PALINDROME WORDS =====")

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reverse Words

print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

# Masked Preview

print("\n\n===== MASKED PREVIEW =====")

masked = text[:5] + "*" * max(0, len(text) - 5)

print(masked)

# Password Validation

print("\n===== PASSWORD AUDITOR =====")

score = 0

# Rule 1: Minimum Length
if len(password) >= 10:
    score += 1
    print("Length: Passed")
else:
    print("Length: Failed")

# Rule 2: Mixed Case
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1
    print("Mixed Case: Passed")
else:
    print("Mixed Case: Failed")

# Rule 3: Contains Digit
if any(ch.isdigit() for ch in password):
    score += 1
    print("Digit: Passed")
else:
    print("Digit: Failed")

# Rule 4: Contains Symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1
    print("Symbol: Passed")
else:
    print("Symbol: Failed")

# Rule 5: No Spaces
if not any(ch.isspace() for ch in password):
    score += 1
    print("No Spaces: Passed")
else:
    print("No Spaces: Failed")

# Final Strength

print("\nPassword Strength Score:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
