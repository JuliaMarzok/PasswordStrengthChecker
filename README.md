# Password Strength Checker

## Project Description

The Password Strength Checker is a cybersecurity
application developed using Python and Tkinter.

The purpose of this application is to evaluate
password strength, identify potential security
weaknesses, and provide recommendations that
encourage better password security practices.

The application operates locally and does not
require an internet connection or database.

## Project Objectives

- Evaluate password strength.
- Identify commonly used passwords.
- Identify predictable password patterns.
- Provide password improvement recommendations.
- Promote password security awareness.
- Protect user privacy.

## Features

- Password input field
- Password length analysis
- Uppercase letter detection
- Lowercase letter detection
- Number detection
- Special character detection
- Common password detection
- Predictable pattern detection
- Password strength rating
- Visual strength indicator
- Password improvement recommendations
- Show and hide password functionality
- Clear password functionality
- Automated software testing

## Technologies Used

- Python 3
- Tkinter
- Regular expressions (re)
- Pathlib
- Unittest
- Visual Studio Code

## Project Structure

    PasswordStrengthChecker/
        main.py
        password_checker.py
        common_passwords.txt
        test_password_checker.py
        README.md

### main.py

Creates the graphical user interface and handles
user interactions, including password input,
buttons, strength ratings, and recommendations.

### password_checker.py

Contains the password analysis logic, character
detection, pattern detection, strength calculation,
and recommendation generation.

### common_passwords.txt

Contains a local list of commonly used passwords
that the application uses during password analysis.

### test_password_checker.py

Contains automated unit tests that verify the
functionality of the password analysis engine.

### README.md

Contains project documentation, installation
instructions, and execution instructions.

## System Requirements

- Python 3
- Tkinter
- Windows, macOS, or Linux
- A graphical desktop environment

Visual Studio Code is optional.

No external Python packages are required.
Tkinter must be available in the Python installation.

## Installation Instructions

1. Download the project folder.
2. Extract the ZIP file if necessary.
3. Install Python 3 if it is not already installed.
4. Open the project folder in Visual Studio Code
   or navigate to the folder using a terminal.

Python can be downloaded from:

https://www.python.org/downloads/

### Verify Python Installation

macOS or Linux:

    python3 --version

Windows:

    py --version

### Verify Tkinter Installation

macOS or Linux:

    python3 -m tkinter

Windows:

    py -m tkinter

A small demonstration window should appear.

If Tkinter is unavailable, install a Python
distribution that includes Tkinter or install
the appropriate Tkinter package for your
operating system.

## Running the Application

Open a terminal inside the project folder.

macOS or Linux:

    python3 main.py

Windows:

    py main.py

The Password Strength Checker application
window should appear.

## How to Use the Application

1. Enter a sample password into the input field.
2. Click Check Password.
3. Review the password strength rating.
4. Review the password analysis.
5. Review the improvement recommendations.
6. Click Show Password to reveal the password.
7. Click Hide Password to conceal the password.
8. Click Clear Password to reset the application.

## Password Strength Ratings

The application assigns one of four ratings:

- Weak
- Moderate
- Strong
- Very Strong

Ratings are determined using password length,
character variety, common password detection,
and predictable pattern detection.

## Running Automated Tests

Open a terminal inside the project folder.

macOS or Linux:

    python3 -m unittest -v

Windows:

    py -m unittest -v

The automated tests evaluate password length,
character detection, strength ratings,
common password detection, predictable
patterns, and recommendations.

## Example Test Cases

| Password | Expected Result |
|---|---|
| abc | Weak |
| password123 | Weak |
| 123456789 | Weak |
| Apple789! | Moderate |
| River!Cloud72Moon | Strong |
| Cedar!Moon82River#Cloud | Very Strong |

## Security and Privacy

All password analysis is performed locally.

The application does not permanently store,
log, or transmit passwords over a network.

The common password file contains reference
passwords only and does not collect passwords
entered by users.

## Limitations

The application uses a simplified password
strength scoring algorithm and a limited
common password list.

The strength rating is an estimate and does
not guarantee that a password is secure.

The application is intended for educational
purposes. Fictional passwords should be used
during testing.

## Future Improvements

Potential future improvements include:

- Expanding the common password list.
- Improving predictable pattern detection.
- Adding more advanced password strength estimation.
- Improving the graphical user interface.
- Adding additional automated tests.

## Author

Julia Marzok

Indiana University of Pennsylvania

Software Engineering Project

Fall 2026