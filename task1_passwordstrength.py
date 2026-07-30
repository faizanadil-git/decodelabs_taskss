"""
Password Strength Checker
DecodeLabs Industrial Training Kit - Project 1
"""

import string

SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`'\"\\"


def check_password_strength(password):
  
    length = len(password)

    checks = {
        "length_8": length >= 8,
        "length_12": length >= 12,
        "has_upper": any(c.isupper() for c in password),
        "has_lower": any(c.islower() for c in password),
        "has_digit": any(c.isdigit() for c in password),
        "has_symbol": any(c in SYMBOLS for c in password),
    }

    # Immediate fail: too short, regardless of other criteria
    if length < 8:
        return {
            "score": 0,
            "strength": "Weak",
            "details": checks,
            "suggestions": ["Password must be at least 8 characters long."],
        }

    # Build a score from character variety + length bonus
    score = sum([
        checks["has_upper"],
        checks["has_lower"],
        checks["has_digit"],
        checks["has_symbol"],
        checks["length_12"],
    ])

    if score <= 2:
        strength = "Weak"
    elif score in (3, 4):
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = []
    if not checks["has_upper"]:
        suggestions.append("Add at least one uppercase letter.")
    if not checks["has_lower"]:
        suggestions.append("Add at least one lowercase letter.")
    if not checks["has_digit"]:
        suggestions.append("Add at least one number.")
    if not checks["has_symbol"]:
        suggestions.append("Add at least one symbol (e.g. !, @, #, $).")
    if not checks["length_12"]:
        suggestions.append("Use 12+ characters for a stronger password.")

    return {
        "score": score,
        "strength": strength,
        "details": checks,
        "suggestions": suggestions,
    }


def print_report(password, result):
    """Pretty-print the strength check result to the console."""
    bar = {"Weak": "🔴🔴🔴", "Medium": "🟡🟡", "Strong": "🟢"}.get(result["strength"], "")
    print(f"\nPassword: {'*' * len(password)}")
    print(f"Strength: {result['strength']}  {bar}  (score: {result['score']}/5)")
    if result["suggestions"]:
        print("Suggestions:")
        for tip in result["suggestions"]:
            print(f"  - {tip}")
    else:
        print("This password meets all strength criteria.")


def main():
    print("=== DecodeLabs Password Strength Checker ===")
    while True:
        password = input("\nEnter a password to check (or 'q' to quit): ")
        if password.lower() == "q":
            print("Goodbye!")
            break
        result = check_password_strength(password)
        print_report(password, result)


if __name__ == "__main__":
    main()