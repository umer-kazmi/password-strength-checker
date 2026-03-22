from __future__ import annotations
import re
from typing import Optional

# some common passwords people use a lot
COMMON_PASSWORDS = [
    "password", "123456", "123456789", "qwerty", "abc123",
    "password1", "111111", "iloveyou", "admin", "letmein",
    "monkey", "1234567", "sunshine", "master", "welcome",
    "shadow", "dragon", "654321", "superman", "michael",
]

def load_wordlist(filepath: str) -> set[str]:
    # try loading custom wordlist if provided
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        return set()

def check_strength(password: str, wordlist: Optional[set[str]] = None) -> dict:
    # check how strong a password is and give it a score out of 100
    issues = []
    tips = []
    score = 0

    length = len(password)
    if length == 0:
        return {
            "score": 0,
            "label": "No Password",
            "issues": ["Password is empty."],
            "tips": ["Enter a password."],
        }

    # checking length first
    if length < 8:
        issues.append(f"Too short ({length} chars). Minimum is 8.")
        tips.append("Make it at least 8 characters.")
        score += length * 2
    elif length < 12:
        score += 20
    elif length < 16:
        score += 30
    else:
        score += 40

    # check character types
    has_lower  = bool(re.search(r"[a-z]", password))
    has_upper  = bool(re.search(r"[A-Z]", password))
    has_digit  = bool(re.search(r"\d",    password))
    has_symbol = bool(re.search(r"[^a-zA-Z0-9]", password))

    variety = sum([has_lower, has_upper, has_digit, has_symbol])
    score += variety * 10 

    if not has_lower:
        issues.append("No lowercase letters.")
        tips.append("Try adding lowercase letters.")
    if not has_upper:
        issues.append("No uppercase letters.")
        tips.append("Try adding uppercase letters.")
    if not has_digit:
        issues.append("No numbers.")
        tips.append("Try adding a number or two.")
    if not has_symbol:
        issues.append("No special characters.")
        tips.append("Try adding symbols like !@#$%.")

    # see if it's a common password
    pw_lower = password.lower()
    all_common = set(COMMON_PASSWORDS) | (wordlist or set())
    if pw_lower in all_common:
        issues.append("This is a very common password.")
        tips.append("Try avoiding common dictionary words.")
        score = max(0, score - 40)

    # common patterns
    if re.search(r"(.)\1{2,}", password):
        issues.append("Has repeated characters.")
        tips.append("Don't repeat the same letter too many times.")
        score = max(0, score - 10)

    # basic sequence check
    if re.search(r"(012|123|234|345|456|567|678|789|890|abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)", pw_lower):
        issues.append("Has sequential characters like 'abc' or '123'.")
        tips.append("Avoid sequences like '123' or 'abc'.")
        score = max(0, score - 10)

    score = min(score, 100)

    # figure out the label
    if score < 20:
        label = "Weak"
    elif score < 40:
        label = "Fair"
    elif score < 60:
        label = "Good"
    elif score < 80:
        label = "Strong"
    else:
        label = "Very Strong"

    return {
        "score": score,
        "label": label,
        "issues": issues,
        "tips": tips,
    }
