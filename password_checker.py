import math
import hashlib
import string

COMMON_PASSWORDS = [
    "password", "123456", "admin", "qwerty",
    "letmein", "welcome", "iloveyou"
]

def calculate_entropy(password):
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)

    if charset == 0:
        return 0

    return len(password) * math.log2(charset)

def check_password(password):
    print("\n🔐 PASSWORD STRENGTH ANALYSIS\n")
    suggestions = []

    # Length check
    if len(password) < 12:
        print("❌ Password length is weak (minimum 12 recommended)")
        suggestions.append("Increase password length to at least 12 characters")
    else:
        print("✅ Good password length")

    # Uppercase
    if not any(c.isupper() for c in password):
        print("❌ No uppercase letters")
        suggestions.append("Add uppercase letters (A-Z)")
    else:
        print("✅ Contains uppercase letters")

    # Lowercase
    if not any(c.islower() for c in password):
        print("❌ No lowercase letters")
        suggestions.append("Add lowercase letters (a-z)")
    else:
        print("✅ Contains lowercase letters")

    # Numbers
    if not any(c.isdigit() for c in password):
        print("❌ No numbers")
        suggestions.append("Add numbers (0-9)")
    else:
        print("✅ Contains numbers")

    # Symbols
    if not any(c in string.punctuation for c in password):
        print("❌ No symbols")
        suggestions.append("Add special characters (!@#$%^&*)")
    else:
        print("✅ Contains symbols")

    # Dictionary check
    if password.lower() in COMMON_PASSWORDS:
        print("❌ Common dictionary password detected")
        suggestions.append("Avoid common or leaked passwords")
    else:
        print("✅ Not a common dictionary password")

    # Entropy
    entropy = calculate_entropy(password)
    print(f"\n🔐 Password Entropy: {entropy:.2f}")
    if entropy < 60:
        suggestions.append("Increase randomness to improve entropy")

    # Hashing
    hashed = hashlib.sha256(password.encode()).hexdigest()
    print(f"\n🔑 SHA-256 Hash:\n{hashed}")

    # Suggestions
    if suggestions:
        print("\n📌 SUGGESTIONS TO IMPROVE PASSWORD:")
        for s in suggestions:
            print(f"- {s}")
    else:
        print("\n🎉 Strong password! No improvements needed.")

password = input("Enter a password to check: ")
check_password(password)
