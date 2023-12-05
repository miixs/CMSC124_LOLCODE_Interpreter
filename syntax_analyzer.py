tokens = []
look_ahead = ()

# ====================================== READING TOKENS ====================================


def ReadTokens(lexemes):
    global tokens
    tokens = lexemes.tokens
    tokens.append('END')


# ====================================== MATCH FUNCITONS FOR LEXEMES ====================================
def matcht(keyword):
    global look_ahead
    print(f'lookahead is here: {look_ahead}')
    if look_ahead[0] == keyword:
        look_ahead = tokens.pop(0)
        print(f"{keyword} found")
    else:
        # print("ERROR!")
        raise StopExecution(f'missing a/an {keyword}')


def matchc(classification):
    global look_ahead
    print(f'lookahead is here: {look_ahead}')
    if look_ahead[1] == classification:
        print(f"{classification}: {look_ahead[0]} found")
        look_ahead = tokens.pop(0)
    else:
        raise StopExecution(f'missing a/an {classification}')


# ====================================== FUNCITONS FOR ABSTRACTIONS ====================================
def codeblock():
    datasection()
    codesection()


def datasection():
    if look_ahead[0] == 'WAZZUP':
        matcht('WAZZUP')
        var_declare()
        matcht('BUHBYE')


def var_declare():
    if look_ahead[0] == 'I HAS A':
        matcht('I HAS A')
        matchc('Identifier')
        if look_ahead[0] == 'ITZ':
            matcht('ITZ')
            matchc('Numbr_Literal')
        var_declare()


def codesection():
    # literal()
    while look_ahead[0] != 'KTHXBYE':
        match look_ahead[1]:
            case 'Input_Statement':
                input()
            case 'Print_Statement':
                output()
            case 'Multiple_Arity_Boolean':
                multiple_arity_boolean()
            case 'Concatenation':
                concat()
            case 'Start_Loop_Statement':
                loop()
            case 'Return':
                break
            case _:
                raise StopExecution(f'an excess {look_ahead[0]}')
            # case _:
            #     raise StopExecution('an excess/unknown command')
        codesection()


def literal():
    if matchc('Yarn_Literal'):
        return True
    elif matchc('Numbr_Literal'):
        return True
    elif matchc('Numbar_Literal'):
        return True
    elif matchc('Troof_Literal'):
        return True
    else:
        return False


def argument():
    matchc('Identifier')


def multi_arity():
    argument()
    if look_ahead[0] == 'AN':
        matcht('AN')
        multi_arity()
    elif look_ahead[1] == 'Identifier':
        raise StopExecution('missing an AN')


def concat():
    if look_ahead[0] == 'SMOOSH':
        matcht('SMOOSH')
        multi_arity()


def allof():
    matcht('ALL OF')
    multi_arity()
    matcht('MKAY')


def anyof():
    matcht('ANY OF')
    multi_arity()
    matcht('MKAY')


def multiple_arity_boolean():
    if look_ahead[0] == 'ANY OF':
        anyof()
    elif look_ahead[0] == 'ALL OF':
        allof()


def output():
    if look_ahead[0] == 'VISIBLE':
        matcht('VISIBLE')
        # print_arg()

# def print_arg():

# def argument():


def input():
    if look_ahead[0] == 'GIMMEH':
        matcht('GIMMEH')
        matchc('Identifier')


def if_then():
    if look_ahead[0] == 'O RLY?':
        matcht('O RLY?')
        matcht('YA RLY')
        # codesection()
        matcht('NO WAI')
        # codsection()
        matcht('OIC')


def switch_case():
    if look_ahead[0] == 'WTF?':
        matcht('WTF?')
        omg_block()
        matcht('OMGWTF')
        # codsection()
        matcht('OIC')


def omg_block():
    if look_ahead[0] == 'OMG':
        matcht('OMG')
        matchc('Yarn_Literal')
        # codesection()
        omg_block()


def loop():
    if look_ahead[0] == 'IM IN YR':
        matcht('IM IN YR')
        matchc('Identifier')
        operation()
        # if look_ahead[0] == 'YR':
        matcht('YR')
        matchc('Identifier')
        condition()
        # expr()
        codesection()
        matcht('IM OUTTA YR')
        matchc('Identifier')


def operation():
    if look_ahead[0] == 'UPPIN':
        matcht('UPPIN')

    elif look_ahead[0] == 'NERFIN':
        matcht('NERFIN')


def condition():
    if look_ahead[0] == 'TIL':
        matcht('TIL')

    elif look_ahead[0] == 'WILE':
        matcht('WILE')


def function_call():
    if look_ahead[0] == 'I IZ':
        matcht('I IZ')
        # func()
        # func_args()
        matcht('MKAY')

# def func_args():
    # codesection()


# ================================ ACTUAL FUNCTION CALL FOR PARSE ===================================

def parse(lexemes):
    print("Hellooooo")
    ReadTokens(lexemes)
    global look_ahead
    look_ahead = tokens.pop(0)
    # print(f'lookahead is here: {look_ahead}')
    if look_ahead[0] == 'HAI':
        try:
            matcht('HAI')
            codeblock()
            matcht('KTHXBYE')
        except StopExecution as error:
            # print("Error")
            return look_ahead, error.value


class StopExecution(Exception):
    def __init__(self, value):
        self.value = value
        super().__init__()
