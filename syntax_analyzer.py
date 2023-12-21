from symbol_table import Symbol_Table

tokens = []
look_ahead = ()
symtable = Symbol_Table()
modify_node = ()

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


# ====================================== HELPER FUNCTIONS =========================================

def AssignDataType(classification):
    match classification:
        case 'Yarn_Literal':
            return 'Yarn'
        case 'Numbr_Literal':
            return 'Numbr'
        case 'Noob_Literal':
            return 'Noob'
        case 'Numbar_Literal':
            return 'Numbar'
        case 'Troof_Literal':
            return 'Troof'
        case 'Arithmetic_Operation':
            return 'Numbr'
        case 'Boolean_Operation':
            return 'Troof'
        case 'Comparison_Operation':
            return 'Troof'
        case 'Relational_Operation':
            return 'Troof'
        case 'Concatenation':
            return 'Yarn'
        case 'Multiple_Arity_Boolean':
            return 'Troof'


def GetSymTableHead():
    global symtable
    return symtable


def multi_arity():
    argument()
    if look_ahead[0] == 'AN':
        matcht('AN')
        multi_arity()
    elif look_ahead[1] == 'Identifier':
        raise StopExecution('missing an AN')


def multiple_arity_args():
    matcht('YR')
    argument()
    if look_ahead[0] == 'AN':
        matcht('AN')
        multiple_arity_args()
    elif look_ahead[1] == 'Identifier':
        raise StopExecution('missing an AN')


def EditTupleValue(arg_tuple, index, value):
    list_form = list(arg_tuple)
    list_form[index] = value
    print("here:", type(list_form[index]), type(value))
    arg_tuple = tuple(list_form)

    return arg_tuple


# ====================================== FUNCITONS FOR ABSTRACTIONS ====================================


def codeblock():
    datasection()
    codesection()


def func_codeblock():
    datasection()
    func_codesection()


def datasection():
    if look_ahead[0] == 'WAZZUP':
        matcht('WAZZUP')
        var_declare()
        matcht('BUHBYE')


def var_declare():
    global modify_node
    if look_ahead[0] == 'I HAS A':
        matcht('I HAS A')
        # Symbol Table PART 2 : Syntax Analysis -- determine the value of identifier from syntax
        # When an Identifier is encountered in the analysis, find it in the symbol table and modify its value accordingly
        if look_ahead[1] == 'Identifier':
            head = GetSymTableHead()
            st_ident = look_ahead[0]
            modify_node = head.lookup_symbol(st_ident)
            modify_node.data_type = "Noob"
            matchc('Identifier')
        else:
            matchc('Identifier')
        if look_ahead[0] == 'ITZ':
            matcht('ITZ')
            modify_node.data_type = AssignDataType(look_ahead[1])
            argument()
        var_declare()


def func_codesection():
    while look_ahead[0] != 'IF U SAY SO':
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
            case 'Start_Switch_Case_Statement':
                switch_case()
            case 'Typecast_Operation':
                typecast()
            case 'Identifier':
                assignment()  # MIGHT BE BUGGY
            case 'Start_Function_Statement':
                define_func()
            case 'Arithmetic_Operation':
                arithmetic_op()
            case 'Boolean_Operation':
                boolean_op()
            case 'Comparison_Operation':
                comparison_op()
            case 'Relational_Operation':
                relational_op()
            case 'Else_Block':
                break
            case 'End_If_Else_Statement':
                break
            case 'Default_Block':
                break
            case 'Noob_Return':
                return_noob()
            case _:
                raise StopExecution(f'an excess {look_ahead[0]}')
            # case _:
            #     raise StopExecution('an excess/unknown command')
        func_codesection()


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
            case 'Start_Switch_Case_Statement':
                switch_case()
            case 'Typecast_Operation':
                typecast()
            case 'Identifier':
                assignment()  # MIGHT BE BUGGY
            case 'Start_Function_Statement':
                define_func()
            case 'Arithmetic_Operation':
                arithmetic_op()
            case 'Boolean_Operation':
                boolean_op()
            case 'Comparison_Operation':
                comparison_op()
            case 'Relational_Operation':
                relational_op()
            case 'Return':
                break
            case _:
                raise StopExecution(f'an excess {look_ahead[0]}')
            # case _:
            #     raise StopExecution('an excess/unknown command')
        codesection()


def literal():
    match look_ahead[1]:
        case 'Yarn_Literal':
            matchc('Yarn_Literal')
        case 'Numbr_Literal':
            matchc('Numbr_Literal')
        case 'Noob_Literal':
            matchc('Noob_Literal')
        case 'Numbar_Literal':
            matchc('Numbar_Literal')
        case 'Troof_Literal':
            matchc('Troof_Literal')
        case _:
            raise StopExecution(f'missing literal')


def typecast():
    if look_ahead[0] == 'MAEK':
        matcht('MAEK')
        matchc('Identifier')
        if look_ahead[0] == 'A':
            matcht('A')
            matchc('Type_Literal')
        elif look_ahead[1] == 'Type_Literal':
            matchc('Type_Literal')
        elif look_ahead[1] == 'Identifier':
            raise StopExecution('missing an A')


def assignment():
    global modify_node
    st_ident = look_ahead[0]
    head = GetSymTableHead()
    modify_node = head.lookup_symbol(st_ident)
    matchc('Identifier')
    if look_ahead[0] == 'IS NOW A':
        matcht('IS NOW A')
        matchc('Type_Literal')
    elif look_ahead[0] == 'R':
        matcht('R')
        modify_node.data_type = AssignDataType(look_ahead[1])
        argument()
    else:
        raise StopExecution('hanging identifier before')


def argument():
    match look_ahead[1]:
        case 'Identifier':
            # [SYMBOL TABLE] If identifier, look for the value of identifier -- this is in the case of IT, usually
            id = symtable.lookup_symbol(look_ahead[0])
            modify_node.value = modify_node.value + id.value
            matchc('Identifier')
        case 'Yarn_Literal':
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0][1:-1]
            else:
                modify_node.value = look_ahead[0][1:-1]
            matchc('Yarn_Literal')
        case 'Numbr_Literal':
            modify_node.value = look_ahead[0]
            matchc('Numbr_Literal')
        case 'Noob_Literal':
            modify_node.value = look_ahead[0]
            matchc('Noob_Literal')
        case 'Numbar_Literal':
            modify_node.value = look_ahead[0]
            matchc('Numbar_Literal')
        case 'Troof_Literal':
            modify_node.value = look_ahead[0]
            matchc('Troof_Literal')
        case _:
            expr()


def expr():
    match look_ahead[1]:
        case 'Arithmetic_Operation':
            arithmetic_op()
        case 'Boolean_Operation':
            boolean_op()
        case 'Comparison_Operation':
            comparison_op()
        case 'Relational_Operation':
            relational_op()
        case 'Concatenation':
            concat()
        case 'Multiple_Arity_Boolean':
            multiple_arity_boolean()
        case _:
            raise StopExecution(f'missing an argument')


def ImplicitTroofToNumbr(arg):
    if arg[0] == "WIN":
        return (1, "Numbr_Literal", arg[2])
    elif arg[0] == "FAIL":
        return (0, "Numbr_Literal", arg[2])


def ImplicitYarnToNumber(arg):
    yarn_value = arg[0][1:-1]
    print("yarnvalue:", yarn_value)
    try:
        int_num = int(yarn_value)
        return (int_num, "Numbr_Literal", arg[2])
    except:
        try:
            float_num = float(yarn_value)
            return (float_num, "Numbar_Literal", arg[2])
        except:
            raise StopExecution(
                "given YARN cannot be typecasted to NUMBR/NUMBR")


def arithmetic_op():
    arithmetic_operation = look_ahead[0]
    matcht(look_ahead[0])
    arg1 = look_ahead
    argument()
    matcht('AN')
    arg2 = look_ahead
    argument()
    print("arg1", arg1)

    # implicit typecast for <TROOF> TO <NUMBR>
    if AssignDataType(arg1[1]) == "Troof":
        arg1 = ImplicitTroofToNumbr(arg1)
    if AssignDataType(arg2[1]) == "Troof":
        arg2 = ImplicitTroofToNumbr(arg2)

    # implicit typecast for <YARN> TO <NUMBR>
    if AssignDataType(arg1[1]) == "Yarn":
        arg1 = ImplicitYarnToNumber(arg1)
    if AssignDataType(arg2[1]) == "Yarn":
        arg2 = ImplicitYarnToNumber(arg2)

    if AssignDataType(arg1[1]) not in ['Numbr', 'Numbar']:
        raise StopExecution("have given an invalid argument previously")

    match arithmetic_operation:
        case 'SUM OF':
            modify_node.value = arg1[0] + arg2[0]
        case 'DIFF OF':
            modify_node.value = arg1[0] - arg2[0]
        case 'PRODUKT OF':
            modify_node.value = arg1[0] * arg2[0]
        case 'QUOSHUNT OF':
            modify_node.value = arg1[0] / arg2[0]
        case 'MOD OF':
            modify_node.value = arg1[0] % arg2[0]
        case 'BIGGR OF':
            modify_node.value = arg1[0] if arg1[0] > arg2[0] else arg2[0]
        case 'SMALLR OF':
            modify_node.value = arg1[0] if arg1[0] < arg2[0] else arg2[0]

    modify_node.data_type = 'Numbar_Literal' if "Numbar_Literal" in [
        arg1[1], arg2[1]] else 'Numbr_Literal'

    if look_ahead[0] == 'O RLY?':
        if_then()


def ImplicitArgToTroof(arg):
    if AssignDataType(arg[1]) == "Noob":
        return ('FAIL', 'Troof_Literal', arg[2])
    elif AssignDataType(arg[1]) in ['Numbr', 'Numbar']:
        if arg[0] > 0:
            return ('WIN', 'Troof_Literal', arg[2])
        else:
            return ('FAIL', 'Troof_Literal', arg[2])
    elif AssignDataType(arg[1]) == "Yarn":
        if arg[0] == "" or arg[0] == '':
            return ('FAIL', 'Troof_Literal', arg[2])
        else:
            return ('WIN', 'Troof_Literal', arg[2])
    else:
        return arg


def boolean_op():
    if look_ahead[0] == 'NOT':
        matcht('NOT')
        arg = look_ahead
        argument()

        arg = ImplicitArgToTroof(arg)

        match arg[0]:
            case 'FAIL':
                modify_node.value = 'WIN'
            case 'WIN':
                modify_node.value = 'FAIL'

        if AssignDataType(arg[1]) != 'Troof':
            raise StopExecution(
                "that there was given an invalid argument previously")

    else:
        boolean_operation = look_ahead[0]
        matcht(look_ahead[0])
        arg1 = look_ahead
        argument()
        matcht('AN')
        arg2 = look_ahead
        argument()

        arg1 = ImplicitArgToTroof(arg1)
        arg2 = ImplicitArgToTroof(arg2)

        match boolean_operation:
            case 'BOTH OF':
                modify_node.value = 'WIN' if (
                    arg1[0] == arg2[0] == 'WIN') else 'FAIL'
            case 'EITHER OF':
                modify_node.value = 'WIN' if (
                    arg1[0] == 'WIN' or arg2[0] == 'WIN') else 'FAIL'
            case 'WON OF':
                modify_node.value = 'WIN' if (
                    arg1[0] == 'WIN' or arg2[0] == 'WIN') else 'FAIL'
                if (arg1[0] == arg2[0] == 'WIN'):
                    modify_node.value = 'FAIL'

        if AssignDataType(arg1[1]) != 'Troof' or AssignDataType(arg2[1]) != 'Troof':
            raise StopExecution(
                "that there was given an invalid argument previously")

    if look_ahead[0] == 'O RLY?':
        if_then()


def comparison_op():
    comparison_operation = look_ahead[0]
    matcht(look_ahead[0])
    arg1 = look_ahead
    argument()
    matcht('AN')
    if look_ahead[0] in ['BIGGR OF', 'SMALLR OF']:
        relational_op(comparison_operation, arg1)

    else:
        arg2 = look_ahead
        argument()
        # insert implicit typecasting before error msg
        if AssignDataType(arg1[1]) != AssignDataType(arg2[1]) or (AssignDataType(arg1[1]) not in ['Numbr', 'Numbar']):
            raise StopExecution(
                "that the arguments given before are not both NUMBRs/NUMBARs")

        match comparison_operation:
            case 'BOTH SAEM':
                modify_node.value = 'WIN' if arg1[0] == arg2[0] else 'FAIL'
            case 'DIFFRINT':
                modify_node.value = 'FAIL' if arg1[0] == arg2[0] else 'WIN'

        if look_ahead[0] == 'O RLY?':
            if_then()


def relational_op(comparison_operation, arg1):
    relational_operation = look_ahead[0]
    if look_ahead[0] == 'BIGGR OF':
        matcht('BIGGR OF')
    elif look_ahead[0] == 'SMALLR OF':
        matcht('SMALLR OF')

    arg1_v2 = look_ahead
    argument()
    matcht('AN')

    arg2 = look_ahead
    argument()

    if AssignDataType(arg1_v2[1]) != AssignDataType(arg2[1]) or AssignDataType(arg1_v2[1]) not in ['Numbr', 'Numbar']:
        raise StopExecution(
            "that the arguments given before are not both NUMBRs/NUMBARs")
    if arg1 != arg1_v2:
        print(arg1, arg1_v2)
        print("asd", AssignDataType(arg1_v2[1]), AssignDataType(arg2[1]))
        raise StopExecution('wrong use of parameters: <x> <x> <y>')

    print("asdasd", comparison_operation, relational_operation)
    match (comparison_operation, relational_operation):
        case ('BOTH SAEM', 'BIGGR OF'):
            modify_node.value = 'WIN' if arg1[0] == arg2[0] and arg1[0] > arg2[0] else 'FAIL'
        case ('BOTH SAEM', 'SMALLR OF'):
            modify_node.value = 'WIN' if arg1[0] == arg2[0] and arg1[0] < arg2[0] else 'FAIL'
        case ('DIFFRINT', 'BIGGR OF'):
            modify_node.value = 'WIN' if arg1[0] != arg2[0] and arg1[0] > arg2[0] else 'FAIL'
        case ('DIFFRINT', 'SMALLR OF'):
            modify_node.value = 'WIN' if arg1[0] != arg2[0] and arg1[0] < arg2[0] else 'FAIL'

    if look_ahead[0] == 'O RLY?':
        if_then()


def concat():
    matcht('SMOOSH')
    multi_arity()


def multiple_arity_boolean():
    if look_ahead[0] == 'ANY OF':
        anyof()
    elif look_ahead[0] == 'ALL OF':
        allof()


def allof():
    matcht('ALL OF')
    multi_arity()
    matcht('MKAY')


def anyof():
    matcht('ANY OF')
    multi_arity()
    matcht('MKAY')


def output():  # print
    if look_ahead[0] == 'VISIBLE':
        matcht('VISIBLE')
        print_output()


def print_output():  # print_arg
    global modify_node
    head = GetSymTableHead()
    modify_node = head.lookup_symbol("IT")
    argument()
    if look_ahead[0] == '+':
        matcht('+')
        print_output()


def define_func():
    if look_ahead[0] == 'HOW IZ I':
        matcht('HOW IZ I')
        # global modify_node
        # st_ident = look_ahead[0]
        # head = GetSymTableHead()
        # modify_node = head.lookup_symbol(st_ident)
        matchc('Identifier')
        multiple_arity_args()
        func_codesection()
        if look_ahead[0] == 'IF U SAY SO':
            matcht('IF U SAY SO')
            # modify_node.value = st_ident
        else:
            raise StopExecution(f'an excess {look_ahead[0]}')


def return_func():
    matcht('FOUND YR')
    argument()


def return_noob():
    matcht('GTFO')


def input():
    if look_ahead[0] == 'GIMMEH':
        matcht('GIMMEH')
        matchc('Identifier')


def if_then():
    if look_ahead[0] == 'O RLY?':
        matcht('O RLY?')
        matcht('YA RLY')
        func_codesection()
        if look_ahead[0] == 'MEBBE':
            mebbe_block()
        matcht('NO WAI')
        func_codesection()
        matcht('OIC')


def mebbe_block():
    if look_ahead[0] == 'MEBBE':
        matcht('MEBBE')
        expr()
        func_codesection()
        mebbe_block()


def switch_case():
    if look_ahead[0] == 'WTF?':
        matcht('WTF?')
        omg_block()
        matcht('OMGWTF')
        func_codesection()
        matcht('OIC')


def omg_block():
    if look_ahead[0] == 'OMG':
        matcht('OMG')
        literal()
        func_codesection()
        omg_block()


def loop():
    if look_ahead[0] == 'IM IN YR':
        matcht('IM IN YR')
        matchc('Identifier')
        operation()
        matcht('YR')
        matchc('Identifier')
        condition()
        expr()
        func_codesection()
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
        define_func()
        func_args()
        matcht('MKAY')


def func_args():
    func_codesection()


# ================================ ACTUAL FUNCTION CALL FOR PARSE ===================================

def parse(lexemes, st):
    ReadTokens(lexemes)
    global look_ahead
    global symtable
    symtable = st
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
