import re


class Lexical_Analyzer:
    def __init__(self, filename):
        self.tokens = []
        self.fxntokens = {}
        self.variables = []
        self.read_program(filename)
        print(self.lolcode)
        self.tokenize()
        self.display_tokens()

    def read_program(self, filename):
        f = open(filename, "r")
        self.lolcode = f.read()
        f.close()

    def remove_comments(self):
        removed_comments = [
            token for token in self.tokens if (token[1] != 'Block_Comment')]
        removed_comments = [
            token for token in removed_comments if (token[1] != 'Inline_Comment')]
        self.tokens = removed_comments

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
            (r'BOTH OF|EITHER OF|WON OF|NOT', 'Boolean_Operation'),
            (r'ALL OF|ANY OF', 'Multiple_Arity_Boolean'),
            (r'BOTH SAEM|DIFFRINT', 'Comparison_Operation'),
            (r'SMOOSH', 'Concatenation'),
            (r'MAEK', 'Typecast_Operation'),
            (r'A|IS NOW A', 'Type_Indicator'),
            (r'VISIBLE', 'Print_Statement'),
            (r'\+', 'Print_Argument'),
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
            (r'NOOB|NUMBR|NUMBAR|YARN|TROOF', 'Type_Literal'),
            (r'WIN|FAIL', 'Troof_Literal'),
            (r'-?[1-9]*0?\.[0-9]+', 'Numbar_Literal'),
            (r'-?0|[1-9]+[0-9]*', 'Numbr_Literal'),
            (r'\'[^\'"]*\'|"[^\'"]*"', 'Yarn_Literal'),
            (r'((?<!O)BTW.*)', 'Inline_Comment'),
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

        fxn_flag = 0
        var_flag = 0
        isfunc_name = 0

        for match in matches:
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
            if classification == 'Numbr_Literal':
                token = int(match.group(classification))
            if classification == 'Numbar_Literal':
                token = float(match.group(classification))
            if classification == 'Variable_Declaration':
                current_key = token
                var_flag = 1
            if isfunc_name == 1:
                function_line = line_count
                isfunc_name = 0
                self.fxntokens[token] = []
                current_key = token
            if classification == 'Start_Function_Statement':
                fxn_flag = 1
                isfunc_name = 1
            if classification == 'End_Function_Statement':
                fxn_flag = 0
                if len(self.fxntokens) > 0:
                    self.fxntokens[current_key].append(('IF U SAY SO', 'End_Function_Statement', line_count))
            if var_flag == 1 and token != current_key:
                self.variables.append((token))
                var_flag = 0
            if fxn_flag == 1 and classification != 'Start_Function_Statement' and line_count != function_line:
                # print(current_key)
                self.fxntokens[current_key].append((token, classification, line_count))
            self.tokens.append((token, classification, line_count))
        print(self.tokens)
        print("======================================================================")
        print(self.fxntokens)
        print("======================================================================")
        print(self.variables)
        # self.handle_spelling_error(RE_keywords)

    def display_tokens(self):
        print("\n\n\n\n======= SHOWING LEXEMES =======")
        for token in self.tokens:
            # if (token[1] == 'Whitespace'):
            # if (token[1] == 'Newline') | (token[1] == 'Whitespace'):
            #     continue
            classification = token[1].replace("_", " ")
            print("{:<15} {:<25} line: {:<10}".format(
                token[0], classification, token[2]))

    def save_tokens(self):
        with open("lexemes.txt", "w") as file:
            for token in self.tokens:
                # if (token[1] == 'Whitespace') or (token[1] == 'Newline'):
                #     continue
                file.write(f'{token}\n')
