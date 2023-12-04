import re


class Lexical_Analyzer:
    def __init__(self, filename):
        self.tokens = []
        self.scan_code(filename)
        print(self.lolcode)
        self.tokenize()
        self.display_tokens()

    def read_program(self, filename):
        f = open(filename, "r")
        self.lolcode = f.read()
        f.close()

    def remove_comments(self):
        removed_comments = re.sub(r"\s+BTW .*\n", "\n\n", self.lolcode)
        multiline_comments = re.findall(
            r"\n\s*OBTW[\s\S]*TLDR\n", removed_comments)
        print("MULTILINE COMMENTS: ", multiline_comments)
        for multiline_comment in multiline_comments:
            RE_newline = re.compile(r"\n")
            matches = RE_newline.finditer(multiline_comment)
            newlines_to_replace = r"\n"
            for match in matches:
                newlines_to_replace += r"\n"

            removed_comments = re.sub(
                multiline_comment, newlines_to_replace, removed_comments)

        self.lolcode = removed_comments

    def remove_indents(self):
        self.lolcode = re.sub(r"[\r\n][^\r\n][\t\s]+", r"\n", self.lolcode)

    def scan_code(self, filename):
        self.read_program(filename)
        self.remove_indents()
        # self.remove_comments()

    def tokenize(self):
        line_count = 1
        comment_lines = 0

        # Determine how many code lines the block comment takes up
        # Rationale: to output accurate error messages, ie. which line
        RE_comments = re.findall(r'\n\s*OBTW[\s\S]*TLDR\n', self.lolcode)
        for comment in RE_comments:
            cLines = re.compile(r"\n")
            matches = cLines.finditer(comment)
            for match in matches:
                comment_lines += 1

        # regex
        RE_keywords = [
            (r'WAZZUP|BUHBYE', 'Data_Section_Delimiter'),
            (r'I HAS A', 'Variable_Declaration'),
            (r'R', 'Assignment'),
            (r'SUM OF|DIFF OF|PRODUKT OF|QUOSHUNT OF|MOD OF|BIGGR OF|SMALLR OF',
             'Arithmetic_Operation'),
            (r'BOTH OF|EITHER OF|WON OF|NOT|ANY OF|ALL OF', 'Boolean_Operation'),
            (r'BOTH SAEM|DIFFRINT', 'Comparison_Operation'),
            (r'SMOOSH', 'Concatenation'),
            (r'MAEK', 'Typecast_Operation'),
            (r'A|IS NOW A', 'Type_Indicator'),
            (r'VISIBLE', 'Print_Statement'),
            (r'GIMMEH', 'Input_Statement'),
            (r'O RLY\?', 'Start_If_Else_Statement'),
            (r'YA RLY', 'If_Block'),
            (r'MEBBE', 'Else_If_Block'),
            (r'NO WAI', 'Else_Block'),
            (r'OIC', 'End_If_Else_Statement'),
            (r'WTF\?', 'Start_Switch_Case_Statement'),
            (r'OMG', 'Case_Block'),
            (r'OMGWTF', 'Default_Block'),
            (r'IM IN YR', 'Start_Loop_Statement'),
            (r'UPPIN|NERFIN', 'Loop_Operation'),
            (r'YR', 'Parameter_Identifier'),
            (r'TIL|WILE', 'Condition_Expression'),
            (r'IM OUTTA YR', 'End_Loop_Statement'),
            (r'HOW IZ I', 'Start_Function_Statement'),
            (r'IF U SAY SO', 'End_Function_Statement'),
            (r'GTFO', 'Noob_Return'),
            (r'FOUND YR', 'Return'),
            (r'ITZ', 'Var_Dec_Identifier'),
            (r'AN', 'Argument_Identifier'),
            (r'I IZ', 'Start_Function_Call'),
            (r'MKAY', 'End_Function_Call'),
        ]

        RE_non_keywords = [
            (r'NOOB|NUMBR|NUMBAR|YAR|TROOF', 'Type_Literal'),
            (r'WIN|FAIL', 'Troof_Literal'),
            (r'-?[1-9]*0?\.[0-9]+', 'Numbar_Literal'),
            (r'-?0|[1-9]+[0-9]*', 'Numbr_Literal'),
            (r'\'.*\'|".*"', 'Yarn_Literal'),
            (r'(?<!O)BTW.*', 'Inline_Comment'),
            (r'^\s*OBTW[\s\S]*TLDR\s*$', 'Block_Comment'),
            (r'[a-zA-Z][a-zA-Z0-9\_]*', 'Identifier'),
        ]

        RE_error_handling = [
            (r'[\r\n]', 'Newline'),
            (r'\s+', 'Whitespace'),
            (r'\S+', 'Invalid')
        ]

        start_end = r'(?P<Code_Delimiter>(^HAI|\sHAI|KTHXBYE$|KTHXBYE\s))'

        keyword_patterns = '|'.join(
            f'(?P<{name}>(?<=\s)({pattern})(?=\s))' for pattern, name in RE_keywords)
        non_keyword_patterns = '|'.join(
            f'(?P<{name}>(?<=\s)({pattern})(?=\s))' for pattern, name in RE_non_keywords)
        error_patterns = '|'.join(
            f'(?P<{name}>{pattern})' for pattern, name in RE_error_handling)
        all_patterns = start_end + '|' + keyword_patterns + \
            '|' + non_keyword_patterns + '|' + error_patterns

        regex = re.compile(all_patterns, re.MULTILINE)

        matches = regex.finditer(self.lolcode)
        # print("SHOWING MATCHES\n\n\n\n\n\n")
        for match in matches:
            # print(match)
            classification = match.lastgroup
            if classification == 'Whitespace':
                continue
            if classification == 'Newline':
                line_count += 1
                continue
            if classification == 'Block_Comment':
                # remove newline appended by above operation
                line_count = line_count + comment_lines - 1
            token = match.group(classification)
            # print("token:" + match.group(classification))
            self.tokens.append((token, classification, line_count))
        # print("\n\n\n\n\n\n")
        # self.handle_spelling_error(RE_keywords)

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

    def display_tokens(self):
        print("\n\n\n\n======= SHOWING LEXEMES =======")
        for token in self.tokens:
            if (token[1] == 'Whitespace'):
                # if (token[1] == 'Newline') | (token[1] == 'Whitespace'):
                continue
            classification = token[1].replace("_", " ")
            print("{:<15} {:<25} line: {:<10}".format(
                token[0], classification, token[2]))

    def save_tokens(self):
        with open("lexemes.txt", "w") as file:
            for token in self.tokens:
                # if (token[1] == 'Whitespace'):
                if (token[1] == 'Newline') | (token[1] == 'Whitespace'):
                    continue
                file.write(f'{token}\n')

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
