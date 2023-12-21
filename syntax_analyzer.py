from symbol_table import Symbol_Table

tokens = []
look_ahead = ()
symtable = Symbol_Table()
modify_node = ()
args = []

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
            argument()
        var_declare()


def loop_codesection():
    while look_ahead[0] != 'IM OUTTA YR':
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
            case 'End_Loop_Statement':
                break
            case 'Noob_Return':
                return_noob()
            case _:
                raise StopExecution(f'an excess {look_ahead[0]}')
            # case _:
            #     raise StopExecution('an excess/unknown command')
        loop_codesection()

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
        argument()
    else:
        raise StopExecution('hanging identifier before')


def argument():
    match look_ahead[1]:
        case 'Identifier':
            # [SYMBOL TABLE] If identifier, look for the value of identifier -- this is in the case of IT, usually
            id = symtable.lookup_symbol(look_ahead[0])
            args.append(id.value)
            modify_node.value = modify_node.value + id.value
            matchc('Identifier')
        case 'Yarn_Literal':
            args.append(look_ahead[0])
            modify_node.data_type = "Yarn"
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0][1:-1]
            else:
                modify_node.value = look_ahead[0][1:-1]
            matchc('Yarn_Literal')
        case 'Numbr_Literal':
            args.append(look_ahead[0])
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0]
            else:
                modify_node.value = look_ahead[0]
                modify_node.data_type = "Numbr"
            matchc('Numbr_Literal')
        case 'Noob_Literal':
            args.append(look_ahead[0])
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0]
            else:
                modify_node.value = look_ahead[0]
                modify_node.data_type = "Noob"
            matchc('Noob_Literal')
        case 'Numbar_Literal':
            args.append(look_ahead[0])
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0]
            else:
                modify_node.value = look_ahead[0]
                modify_node.data_type = "Numbar"
            matchc('Numbar_Literal')
        case 'Troof_Literal':
            args.append(look_ahead[0])
            if modify_node.name == "IT":
                modify_node.value = modify_node.value + look_ahead[0]
            else:
                modify_node.value = look_ahead[0]
                modify_node.data_type = "Troof"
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
            return 'comparison'
        case 'Relational_Operation':
            relational_op()
        case 'Concatenation':
            concat()
        case 'Multiple_Arity_Boolean':
            multiple_arity_boolean()
        case _:
            raise StopExecution(f'missing an argument')


def arithmetic_op():
    matcht(look_ahead[0])
    argument()
    matcht('AN')
    argument()
    if look_ahead[0] == 'O RLY?':
        if_then()


def boolean_op():
    if look_ahead[0] == 'NOT':
        matcht('NOT')
        argument()
    else:
        matcht(look_ahead[0])
        argument()
        matcht('AN')
        argument()
    if look_ahead[0] == 'O RLY?':
        if_then()


def comparison_op():
    matcht(look_ahead[0])
    args.clear()
    argument()
    matcht('AN')
    argument()

    if look_ahead[0] == 'O RLY?':
        if_then()


def relational_op():
    matcht(look_ahead[0])
    argument()
    matcht('AN')
    if look_ahead[0] == 'BIGGR OF':
        matcht('BIGGR OF')
    elif look_ahead[0] == 'SMALLR OF':
        matcht('SMALLR OF')
    else:
        raise StopExecution('missing BIGGR/SMALLR OF')
    argument()
    matcht('AN')
    argument()

    if look_ahead[0] == 'O RLY?':
        if_then()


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


def concat():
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


def output():  # print
    if look_ahead[0] == 'VISIBLE':
        matcht('VISIBLE')
        print_output()


def print_output():  # print_arg
    global modify_node
    modify_node = symtable.lookup_symbol("IT")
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
    global modify_node
    global args
    if look_ahead[0] == 'IM IN YR':
        matcht('IM IN YR')
        matchc('Identifier')
        operation()
        matcht('YR')

        st_ident = look_ahead[0]
        head = GetSymTableHead()
        modify_node = head.lookup_symbol(st_ident)
        # [GLOBAL NODE] we are now looking at the correct node/symbol in the symtable
        if modify_node:
            if modify_node.data_type == 'Numbr' or modify_node.data_type == 'Numbar':
                # if data_type can be cast to an enumerable type, assign it to an iterator var
                iterator = modify_node.value
                # print(temp_operand)
            else:
                raise StopExecution(f'non-enumerable data type for loop operation')
        else:
            raise StopExecution(f'looking for Numbr/Numbar for operation')
        
        matchc('Identifier')

        # LOOK for the condition of the loop to be met by the _iterator, store it to a variable
        condition()
        
        expr()
        loop_codesection()
        end_loop()


def end_loop():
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
        return 'TIL'

    elif look_ahead[0] == 'WILE':
        matcht('WILE')
        return 'WILE'


def function_call():
    if look_ahead[0] == 'I IZ':
        matcht('I IZ')
        define_func()
        func_args()
        matcht('MKAY')


def func_args():
    func_codesection()


def GetSymTableHead():
    global symtable
    return symtable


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
