import re
from pathlib import Path


def check_password(password):

    score = 0
    recommendations = []


    length = len(password)

    if length >= 15:
        score += 3
    elif length >= 8:
        score += 1

    if length < 15:
        recommendations.append(
            "Use at least 15 characters."
        )


    uppercase = any(
        character.isupper()
        for character in password
    )


    lowercase = any(
        character.islower()
        for character in password
    )


    numbers = any(
        character.isdigit()
        for character in password
    )


    special = any(
        not character.isalnum()
        and not character.isspace()
        for character in password
    )


    variety = sum([
        uppercase,
        lowercase,
        numbers,
        special
    ])

    if variety >= 3:
        score += 1

    if variety < 2:
        recommendations.append(
            "Consider using a greater variety of characters."
        )


    file_path = Path(__file__).with_name(
        "common_passwords.txt"
    )


    with open(file_path, "r", encoding="utf-8") as file:

        common_passwords = {
            line.strip().lower()
            for line in file
        }


    common = password.lower() in common_passwords

    if common:
        recommendations.append(
            "Avoid commonly used passwords."
        )


    pattern = bool(re.search(
        r"1234|abcd|qwerty|password|(.)\1{3}",
        password.lower()
    ))

    if pattern:
        recommendations.append(
            "Avoid predictable sequences and repeated characters."
        )


    if length >= 20:
        score += 1


    if common or length < 8:

        strength = "Weak"

    elif pattern or score < 3:

        strength = "Moderate"

    elif score < 5:

        strength = "Strong"

    else:

        strength = "Very Strong"


    if not recommendations:

        recommendations.append(
            "Use a unique password for every account."
        )


    return {
        "length": length,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "numbers": numbers,
        "special": special,
        "common": common,
        "pattern": pattern,
        "strength": strength,
        "recommendations": recommendations
    }
