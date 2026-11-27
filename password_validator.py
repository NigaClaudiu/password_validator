password = input("Enter your password: ")
def validate_password(password):
    has_digit = False
    has_upper = False
    has_lower = False
    has_special = False


    for digit in password:
        if digit.isdigit():
            has_digit = True
        if digit.isupper():
            has_upper = True
        if digit.islower():
            has_lower = True
        if not digit.isdigit() and not digit.isalpha():
            has_special = True
    if not has_digit:
        print("Password must contain a digit")
    if not has_upper:
        print("Password must contain a uppercase letter")
    if not has_lower:
        print("Password must contain a lowercase letter")
    if not has_special:
        print("Password must contain a special character")
    if len(password) < 8:
        print("Password must be at least 8 characters")
    if has_digit and len(password) >= 8 and has_upper and has_lower and has_special:
        return True
    else:
        return False
if validate_password(password):
    print("Password is valid")
else:
    print("Password is not valid")


