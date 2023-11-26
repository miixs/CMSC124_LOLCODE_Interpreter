import re


class Regex_for_Lexemes:
    keyword = r"\b(HAI|KTHXBYE|WAZZUP|BUHBYE|BTW|OBTW|TLDR|I HAS A|ITZ|R|SUM OF|DIFF OF|PRODUKT OF|QUOSHUNT OF|MOD OF|BIGGR OF|SMALLR OF|BOTH OF|EITHER OF|WON OF|NOT|ANY OF|ALL OF|BOTH SAEM|DIFFRINT|SMOOSH|MAEK|A|IS NOW A|VISIBLE|GIMMEH|O RLY\?|YA RLY|MEBBE|NO WAI|OIC|WTF\?|OMG|OMGWTF|IM IN YR|UPPIN|NERFIN|YR|TIL|WILE|IM OUTTA YR|HOW IZ I|IF U SAY SO|GTFO|FOUND YR|I IZ|MKAY)\b"
    type = r"\b(NOOB|NUMBR|NUMBAR|YAR|TROOF)\b"
    troof = r"\b(WIN|FAIL)\b"
    numbr = r"-?\d+"
    numbar = r"(-?\d+\.\d*)|(\.\d+)"
    yarn = r"(\'.*\'|\".*\")"
    identifier = r"[a-zA-Z][a-zA-Z0-9\_]*"


class LolcodeLexer:
    def __init__(self, source_code):
        self.source_code = source_code
        self.tokens = []

    def tokenize(self):
        # Define regular expressions for different token types
        token_patterns = [
            (r'HAI', 'Code Delimiter'),
            (r'KTHXBYE', 'Code Delimiter'),
            (r'WAZZUP', 'Data Section Delimiter'),
            (r'BUHBYE', 'Data Section Delimiter'),
            (r'I HAS A', 'Variable Declaration'),
            (r'R', 'Assignment'),
            (r'SUM OF', 'Arithmetic Operation'),
            (r'DIFF OF', 'Arithmetic Operation'),
            (r'PRODUKT OF', 'Arithmetic Operation'),
            (r'QUOSHUNT OF', 'Arithmetic Operation'),
            (r'MOD OF', 'Arithmetic Operation'),
            (r'BIGGR OF', 'Arithmetic Operation'),
            (r'SMALLR OF', 'Arithmetic Operation'),
            (r'BOTH OF', 'Boolean Operation'),
            (r'EITHER OF', 'Boolean Operation'),
            (r'WON OF', 'Boolean Operation'),
            (r'NOT', 'Boolean Operation'),
            (r'ANY OF', 'Boolean Operation'),
            (r'ALL OF', 'Boolean Operation'),
            (r'BOTH SAEM', 'Comparison Operation'),
            (r'DIFFRINT', 'Comparison Operation'),
            (r'SMOOSH', 'Concatenation'),
            (r'MAEK', 'Typecast Operation'),
            (r'A', 'Type Indicator'),
            (r'IS NOW A', 'Type Indicator'),
            (r'VISIBLE', 'Print Statement'),
            (r'GIMMEH', 'Input Statement'),
            (r'O RLY\?', 'Start If-Else Statement'),
            (r'YA RLY', 'If Block'),
            (r'MEBBE', 'Else If Block'),
            (r'NO WAI', 'Else Block'),
            (r'OIC', 'End If-Else Statement'),
            (r'WTF\?', 'Start Switch-Case Statement'),
            (r'OMG', 'Case Block'),
            (r'OMGWTF', 'Default Block'),
            (r'IM IN YR', 'Start Loop Statement'),
            (r'UPPIN', 'Loop Operation'),
            (r'NERFIN', 'Loop Operation'),
            (r'YR', 'Parameter Identifier'),
            (r'TIL', 'Condition Expression'),
            (r'WILE', 'Condition Expression'),
            (r'IM OUTTA YR', 'End Loop Statement'),
            (r'HOW IZ I', 'Start Function Statement'),
            (r'IF U SAY SO', 'End Function Statement'),
            (r'GTFO', 'Noob Return'),
            (r'FOUND YR', 'Return'),
            (r'I IZ', 'Start Function Call'),
            (r'MKAY', 'End Function Call'),
            (r'NOOB|NUMBR|NUMBAR|YAR|TROOF', 'Type Literal'),
            (r'WIN|FAIL', 'Troof Literal'),
            (r'MKAY', 'End Function Call'),
            (r'-?[1-9][0-9]*', 'Numbr Literal'),
            (r'-?([1-9][0-9])?\.[0-9]*', 'Numbar Literal'),
            (r'(\'.*\'|\".*\")', 'Yarn Literal'),
            (r'[a-zA-Z][a-zA-Z0-9\_]*', 'Identifier'),
            (r'[\r\n]+', 'NEWLINE'),
            (r'\s+', 'WHITESPACE'),
            (r'\S+', 'INVALID'),
        ]
        combined_patterns = '|'.join(
            f'(?P<{name}>{pattern})' for pattern, name in token_patterns)
        regex = re.compile(combined_patterns, re.MULTILINE)

        matches = regex.finditer(self.source_code)
        for match in matches:
            token_type = match.lastgroup
            value = match.group(token_type)
            self.tokens.append((token_type, value))

    def display_tokens(self):
        for token in self.tokens:
            print(token)
