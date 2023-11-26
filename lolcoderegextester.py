import re
from regex import Regex_for_Lexemes as RE

regex = r"O RLY\?"

f = open("code.lol", "r")
lolcode = f.read()
# for line in lolcode:
#     line.strip()
print(lolcode)
print("REGEX TEST")
regex_str = re.findall(regex, lolcode)
print(regex_str)
f.close()
