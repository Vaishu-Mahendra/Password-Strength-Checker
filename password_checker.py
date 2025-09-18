import re

def check_password_strength(password):
    checks = {
        "length>=8": len(password) >= 8,
        "digit": re.search(r"\d", password) is not None,
        "upper": re.search(r"[A-Z]", password) is not None,
        "lower": re.search(r"[a-z]", password) is not None,
        "symbol": re.search(r"[!@#$%^&*(),.?\":{}|<>_-]", password) is not None
    }
    score = sum(checks.values())
    if score == 5:
        level = "Strong ✅"
    elif score >= 3:
        level = "Medium ⚠️"
    else:
        level = "Weak ❌"
    return level, checks

if __name__ == "__main__":
    pw = input("Enter a password to test: ")
    level, checks = check_password_strength(pw)
    print(f"Password strength: {level}")
    for k,v in checks.items():
        print(f" - {k}: {'OK' if v else 'MISSING'}")
