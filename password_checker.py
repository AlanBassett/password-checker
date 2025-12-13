import re

#allows multiple password checks, q quits it
while True:
    password = input("Enter a password to evaluate (or type 'q' to quit): ")
    if password.lower() == "q":
        print("Goodbye!")
        break

    score = 0

    if len(password) >= 12:
        score +=1
    if re.search(r"[A-Z]", password):
        score +=1
    if re.search(r"[a-z]", password):
        score +=1
    if re.search(r"[0-9]", password):
        score +=1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score +=1

    if score <=2:
        print("Weak Password")
    elif score <=4:
        print("Moderate Password")
    else:
        print("Strong Password")