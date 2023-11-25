# _______________________________________________________________________________________________ REGEX TESTER FOR MILESTONE 1

import re

# _______________________________________________________________________________________________ WORKSPACE


# _______________________________________________________________________________________ ENTER THE REGEX HERE

yourREGEX = "\bHAI\b"

# _______________________________________________________________________________________ THE CODE
# 1.2 123.1 -1.1 .1 1. +232 a23 "2.0" '123.1
# HAI HAELLO ASDHAI

pattern = re.compile(yourREGEX)

while (1):
    testss = input("Enter the string: ")
    tests = testss.strip().split(" ")
    for test in tests:
        if test == ".":
            print("\nExiting...\n")
            exit(1)

        if re.fullmatch(pattern, test):
            print(
                f"\n'{test}' is VALID!")
        else:
            print(
                f"\n'{test}' is INVALID!")
