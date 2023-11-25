import re


def read_program(filename):
    f = open(filename, "r")
    lolcode = f.read()
    f.close()
    return lolcode


def remove_comments(lolcode):
    removed_single_comments = re.sub(r"BTW .*\n", "", lolcode)
    lolcode_removed_comments = re.sub(
        r"OBTW .*TLDR", "", removed_single_comments)
    return lolcode_removed_comments


def remove_indents(lolcode):
    return re.sub(r"\n\s+", r"\n", lolcode)


def scan_code(lolcode):
    return remove_indents(remove_comments(lolcode))


RE_keyword = r"\b(HAI|KTHXBYE|WAZZUP|BUHBYE|BTW|OBTW|TLDR|I HAS A|ITZ|R|SUM OF|DIFF OF|PRODUKT OF|QUOSHUNT OF|MOD OF|BIGGR OF|SMALLR OF|BOTH OF|EITHER OF|WON OF|NOT|ANY OF|ALL OF|BOTH SAEM|DIFFRINT|SMOOSH|MAEK|A|IS NOW A|VISIBLE|GIMMEH|O RLY?|YA RLY|MEBBE|NO WAI|OIC|WTF?|OMG|OMGWTF|IM IN YR|UPPIN|NERFIN|YR|TIL|WILE|IM OUTTA YR|HOW IZ I|IF U SAY SO|GTFO|FOUND YR|I IZ|MKAY)\b"
RE_type = r"\b(NOOB|NUMBR|NUMBAR|YARN|TROOF)\b"
RE_troof = r"\b(WIN|FAIL)\b"
RE_numbr = r"-?\d+"
RE_numbar = r"(-?\d+\.\d*)|(\.\d+)"
RE_yarn = r"(\'.*\'|\".*\")"
RE_specialchar = r"[$&+,:;=?@#|'<>.-^*()%!]"
RE_identifier = r"[a-zA-Z][a-zA-Z0-9\_]*"

# keywords = []
# types = []
# troofs = []
# numbrs = []
# numbars = []
# yarns = []
# identifiers = []

# lexeme_counter = 0


# ============================== SCAN CODE ==========================

lolcode = read_program("code.lol")
scanned_lolcode = scan_code(lolcode)
# print(scanned_lolcode)
lines = scanned_lolcode.split("\n")
print(lines)


# ============================= ANALYZE CODE =========================

keywords = re.findall(RE_keyword, scanned_lolcode)
analyzed_lolcode = re.sub(RE_keyword, "", scanned_lolcode)

types = re.findall(RE_type, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_keyword, "", analyzed_lolcode)

troofs = re.findall(RE_troof, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_troof, "", analyzed_lolcode)

numbrs = re.findall(RE_numbr, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_numbr, "", analyzed_lolcode)

numbars = re.findall(RE_numbar, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_numbar, "", analyzed_lolcode)

yarns = re.findall(RE_yarn, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_yarn, "", analyzed_lolcode)

identifiers = re.findall(RE_identifier, analyzed_lolcode)
analyzed_lolcode = re.sub(RE_identifier, "", analyzed_lolcode)

print(analyzed_lolcode)

print("There Are ", len(keywords), "keywords: ", keywords)
print("\n")

print("There Are ", len(types), "types: ", types)
print("\n")

print("There Are ", len(troofs), "troofs: ", troofs)
print("\n")

print("There Are ", len(numbrs), "numbrs: ", numbrs)
print("\n")

print("There Are ", len(numbars), "numbars: ", numbars)
print("\n")

print("There Are ", len(yarns), "yarns: ", yarns)
print("\n")

print("There Are ", len(identifiers), "identifiers: ", identifiers)
print("\n")

# print("There Are ", len(Keywords_Output), "Keywords: ", Keywords_Output)
# print("\n")
# print("There Are ", len(Identifiers_Output),
#       "Identifiers: ", Identifiers_Output)
# print("\n")
# print("There Are ", len(Headers_Output), "Header Files: ", Headers_Output)
# print("\n")
# print("There Are", len(Symbols_Output), "Symbols:", Symbols_Output)
# print("\n")
# print("There Are ", len(Numerals_Output), "Numerals:", Numerals_Output)
# print("\n")
