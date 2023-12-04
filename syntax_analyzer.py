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
        print("ERROR!")


def matchc(classification):
    global look_ahead
    print(f'lookahead is here: {look_ahead}')
    if look_ahead[1] == classification:
        print(f"{classification}: {look_ahead[0]} found")
        look_ahead = tokens.pop(0)
    else:
        print("ERROR!")
        return -1


# ====================================== FUNCITONS FOR ABSTRACTIONS ====================================
def codeblock():
    datasection()
    # codesection()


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

    elif look_ahead[0] == 'BUHBYE':
        return


# ================================ ACTUAL FUNCTION CALL FOR PARSE ===================================

def parse(lexemes):
    ReadTokens(lexemes)
    global look_ahead
    look_ahead = tokens.pop(0)
    # print(f'lookahead is here: {look_ahead}')
    if look_ahead[0] == 'HAI':
        matcht('HAI')
        codeblock()
        matcht('KTHXBYE')

    return look_ahead
