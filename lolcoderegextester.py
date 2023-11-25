import re

RE_keyword = r"\b(HAI|KTHXBYE|WAZZUP|BUHBYE|BTW|OBTW|TLDR|I HAS A|ITZ|R|SUM OF|DIFF OF|PRODUKT OF|QUOSHUNT OF|MOD OF|BIGGR OF|SMALLR OF|BOTH OF|EITHER OF|WON OF|NOT|ANY OF|ALL OF|BOTH SAEM|DIFFRINT|SMOOSH|MAEK|A|IS NOW A|VISIBLE|GIMMEH|O RLY\?|YA RLY|MEBBE|NO WAI|OIC|WTF\?|OMG|OMGWTF|IM IN YR|UPPIN|NERFIN|YR|TIL|WILE|IM OUTTA YR|HOW IZ I|IF U SAY SO|GTFO|FOUND YR|I IZ|MKAY)\b"
RE_type = r"\b(NOOB|NUMBR|NUMBAR|YAR|TROOF)\b"
RE_troof = r"\b(WIN|FAIL)\b"
RE_numbr = r"-?\d+"
RE_numbar = r"(-?\d+\.\d*)|(\.\d+)"
RE_yarn = r"(\'.*\'|\".*\")"
RE_identifier = r"[a-zA-Z][a-zA-Z0-9\_]*"

regex = r"\bHAI\b"

f = open("code.lol", "r")
lolcode = f.read()
# for line in lolcode:
#     line.strip()
print(lolcode)
print("REGEX TEST")
regex_str = re.findall(RE_yarn, lolcode)
print(regex_str)
f.close()
