import validator

test_emails = ['badru@gmail.com', 'not-an-email', '@b.c']
test_passwords = ['abc', 'password1', 'Secure99']
test_numbers = [-5, 0, 42]

# Email validation
for email in test_emails:
    if validator.is_valid_email(email):
        print(email, "-> VALID")
    else:
        print(email, "-> INVALID")

# Password validation
for pwd in test_passwords:
    if validator.is_strong_password(pwd):
        print(pwd, "-> VALID")
    else:
        print(pwd, "-> INVALID")

# Number validation
for number in test_numbers:
    if validator.is_positive(number):
        print(number, "-> VALID")
    else:
        print(number, "-> INVALID")