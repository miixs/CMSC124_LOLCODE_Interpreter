import re


def remove_indents(self):
    self.lolcode = re.sub(r"[\r\n][^\S]", r"\n", self.lolcode)


def handle_spelling_error(self, RE_keywords):
    print("========POTENTIAL ERRORS=======")
    # list of strings of all keyword regexes
    RE_keywords_in_list = [a.replace("\\", "").split(
        '|') for (a, b) in RE_keywords]
    RE_keywords_in_list = [
        item for sublist in RE_keywords_in_list for item in sublist]
    RE_keywords_in_list.extend(["HAI", "KTHXBYE"])

    # find token that looks like a keyword
    for token in self.tokens:
        if (token[1] == "Identifier") & (len(token[0]) > 1):
            print(token[0])
            for keyword in RE_keywords_in_list:
                # print(f'{token}: {keyword}')
                if (self.compare_strings(token[0], keyword)):
                    print(f"{token[0]}: u might mean {keyword}")
    # print(RE_keywords_in_list)
    print("\n\n\n\n\n\n")


def compare_strings(self, str1, str2):
    # not a spelling error
    if abs(len(str1) - len(str2)) > 1:
        return False

    num_of_diff_char = 0
    length = len(str1) if len(str1) < len(str2) else len(str2)

    # if equal length, and only 1 diff char: spelling mistake
    if len(str1) == len(str2):
        print(str1, str2)
        for i in range(length):
            if str1[i] != str2[i]:
                num_of_diff_char += 1
            print(str1[i], str2[i], num_of_diff_char)
        return (num_of_diff_char == 1)
    # if unequal length, delete the one extra char and see if equal
    # else:
    #     removed_char = str2.replace(diffchar, "")
    return False
