from symbol_table import Symbol_Table
from lolcode_functions import Functions
from print_list import Print_List
import tkinter as tk

tokens = []
look_ahead = ()
symtable = Symbol_Table()
modify_node = ()
functions = Functions()
print_args = []
func_tokens = {}
print_queue = Print_List()

# ====================================== HELPER FOR INPUT ================================


class PauseForInput:
    def __init__(self):
        self.input = ''

    def get_input(self, *args):
        widget = GetTerminal()
        window = GetWindow()
        text = widget.get("1.0", tk.END).strip()
        text = text.split('\n')[-1]
        print("Attempting to input this:", str(text))
        if text:
            self.input = str(text)
            window.after(20, self.resume_program())

    def resume_program(self):
        window = GetWindow()
        window.quit()

    def return_input(self):
        return self.input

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
    head = GetSymTableHead()
    idtype = head.lookup_symbol(look_ahead[0])
    print(f'lookahead is here: {look_ahead}')
    if look_ahead[1] == classification:
        if idtype != None:
            print(
                f"{classification}: {look_ahead[0]} found of type {idtype.type}")
        else:
            print(f"{classification}: {look_ahead[0]} found")
        look_ahead = tokens.pop(0)
    else:
        raise StopExecution(f'missing a/an {classification}')


# ====================================== HELPER FUNCTIONS =========================================


def SearchForFunction(funcName):
    for key, value in func_tokens.items():
        if funcName in key:
            return value
    raise StopExecution(f'an unused/empty function')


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


# def get_Input(event):
#     widget = GetTerminal()
#     text_content = widget.get("1.0", tk.END)
#     lines = text_content.split('\n')
#     input = lines[-2] if lines[-1] == '' else lines[-1]

#     print("Input:", input)

#     return input


def GetWindow():
    global root
    return root


def GetTerminal():
    global terminal
    return terminal


def GetSymTableHead():
    global symtable
    return symtable


def GetFxnHead():
    global functions
    return functions


def multiple_arity_args(param_type):
    matcht('YR')
    if param_type == 'Formal':
        arg = ((look_ahead[0], look_ahead[1]))
        print(arg)
        print("HEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEERE")
        argument()
    else:
        arg = argument()
    print(arg)
    if look_ahead[0] == 'AN':
        matcht('AN')
        arg_addtl = multiple_arity_args(param_type)
        return (arg, arg_addtl)

    elif look_ahead[1] == 'Identifier':
        return arg

    return arg


def GetKeywordToSignifyCodeBlockEnd(type):
    match type:
        case 'switch':
            return ['OIC', 'OMG', 'OMGWTF', 'GTFO']
        case 'if-else':
            return ['OIC', 'MEBBE', 'NO WAI']
        case 'loop':
            return ['IM OUTTA YR']
        case 'expr':
            return ['END']
        case 'main':
            return ['KTHXBYE']


# ====================================== IMPLICIT TYPECASTING ==========================================


def ImplicitTroofToNumbr(arg):
    if arg[0] == "WIN":
        return (1, "Numbr")
    elif arg[0] == "FAIL":
        return (0, "Numbr")


def ImplicitYarnToNumber(arg):
    yarn_value = arg[0][1:-1]
    print("yarnvalue:", yarn_value, "arg:", arg)
    try:
        int_num = int(yarn_value)
        return (int_num, "Numbr")
    except:
        try:
            float_num = float(yarn_value)
            return (float_num, "Numbar")
        except:
            raise StopExecution(
                "given YARN cannot be typecasted to NUMBR/NUMBR")


def ImplicitArgToTroof(arg):
    if arg[1] == "Noob":
        return ('FAIL', 'Troof')
    elif arg[1] in ['Numbr', 'Numbar']:
        if arg[0] != 0:
            return ('WIN', 'Troof')
        else:
            return ('FAIL', 'Troof')
    elif arg[1] == "Yarn":
        if arg[0] == "" or arg[0] == '':
            return ('FAIL', 'Troof')
        else:
            return ('WIN', 'Troof')
    else:
        return arg


def ImplicitArgToYarn(arg):
    print(arg[0])
    if arg[1] == "Noob":
        return ('""', 'Yarn')
    if arg[1] == 'Yarn':
        return arg
    else:
        return (f'"{str(arg[0])}"', 'Yarn')


# ====================================== EXPLICIT TYPECASTING ==========================================
def ExplicitArgToNumbar(arg):
    argtype = arg[0]
    argval = arg[1]
    match argtype:
        case "Numbr":
            return (float(argval))
        case "Yarn":
            yarn_value = arg[0][1:-1]
            try:
                return float(yarn_value)
            except:
                raise StopExecution(
                    "given YARN cannot be typecasted to NUMBR/NUMBAR")
        case "Troof":
            if argval == 'WIN':
                return float(1)
            else:
                return float(0)
        case "Numbar":
            return argval
        case _:
            raise StopExecution(
                f'given {argtype} cannot be typecast into NUMBAR')


def ExplicitArgToNumbr(arg):
    argtype = arg[0]
    argval = arg[1]
    match argtype:
        case "Numbar":
            new_int = int(argval)
            # print("NEW INTTTTTTTTTTTTTTTTTTTTTTTTTTTT: " + new_int)
            return new_int
        case "Yarn":
            try:
                int_num = int(argval)
                return int_num
            except:
                try:
                    float_num = float(argval)
                    f_toInt = int(float_num)
                    return f_toInt
                except:
                    raise StopExecution(
                        "given YARN cannot be typecasted to NUMBR")
        case "Troof":
            if argval == 'WIN':
                return 1
            if argval == 'FAIL':
                return 0
        case "Numbr":
            return argval
        case _:
            raise StopExecution(
                f'given {argtype} cannot be typecast into NUMBR')


def ExplicitArgToTroof(arg):
    argtype = arg[0]
    argval = arg[1]
    if argtype == "Noob":
        return "FAIL"
    elif argtype in ['Numbr', 'Numbar']:
        if argval > 0:
            return "WIN"
        else:
            return "FAIL"
    elif argtype == "Yarn":
        if argval == "" or argval == '':
            return "FAIL"
        else:
            return "WIN"
    elif argtype == "Troof":
        return argval
    else:
        raise StopExecution(f'given {argtype} cannot be typecast into TROOF')


def ExplicitArgToYarn(arg):
    argtype = arg[0]
    argval = arg[1]
    match argtype:
        case "Numbar":
            return (f'"{str(argval)}"')
        case "Numbr":
            return (f'"{str(argval)}"')
        case "Noob":
            return '""'
        case "Yarn":
            return argval
        case _:
            raise StopExecution(
                f'given {argtype} cannot be typecast into YARN')


# ====================================== FUNCITONS FOR ABSTRACTIONS ====================================


def codeblock():
    func_declare()
    datasection()
    codesection('main')


def datasection():
    if look_ahead[0] == 'WAZZUP':
        matcht('WAZZUP')
        var_declare()
        matcht('BUHBYE')


def func_declare():
    if look_ahead[1] == 'Start_Function_Statement':
        define_func()
        func_declare()
    else:
        return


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
            value, data_type = argument()
            modify_node.value = value
            modify_node.data_type = data_type
        var_declare()


def loop_codesection():
    while look_ahead[0] != 'IM OUTTA YR':
        match look_ahead[1]:
            case 'Input_Statement':
                input('')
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
                typecast(1)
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


def func_codesection(param_type, func_name):
    global modify_node
    head = GetSymTableHead()
    modify_node = head.lookup_symbol('IT')
    while look_ahead[0] != 'IF U SAY SO':
        match look_ahead[1]:
            case 'Input_Statement':
                input(param_type)
            case 'Print_Statement':
                output(param_type)
            case 'Multiple_Arity_Boolean':
                multiple_arity_boolean()
            case 'Concatenation':
                concat()
            case 'Start_Loop_Statement':
                loop()
            case 'Start_Switch_Case_Statement':
                switch_case()
            case 'Typecast_Operation':
                typecast(1)
            case 'Identifier':
                assignment()  # MIGHT BE BUGGY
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
            case 'Return':
                head = GetFxnHead()
                toggle = head.lookup_fxn(func_name)
                toggle.returned = True
                return_func(param_type)
            case 'Noob_Return':
                head = GetFxnHead()
                toggle = head.lookup_fxn(func_name)
                toggle.returned = True
                return_noob(param_type)
            case _:
                raise StopExecution(f'an excess {look_ahead[0]}')
            # case _:
            #     raise StopExecution('an excess/unknown command')
        func_codesection(param_type, func_name)


def codesection(type):
    code_block_ender = GetKeywordToSignifyCodeBlockEnd(type)
    global modify_node
    head = GetSymTableHead()
    modify_node = head.lookup_symbol('IT')
    while look_ahead[0] not in code_block_ender:
        match look_ahead[1]:
            case 'Input_Statement':
                input('Actual')
            case 'Print_Statement':
                print("went here")
                output('Actual')
            case 'Multiple_Arity_Boolean':
                multiple_arity_boolean()
            case 'Concatenation':
                concat()
            case 'Start_Loop_Statement':
                loop()
            case 'Start_Switch_Case_Statement':
                switch_case()
            case 'Typecast_Operation':
                typecast(1)
            case 'Identifier':
                assignment()  # MIGHT BE BUGGY
            case 'Start_Function_Call':
                function_call()
            case 'Start_If_Else_Statement':
                if_then()
            case 'Return':
                break
            case _:
                modify_node.value, modify_node.data_type = argument()
            # case _:
            #     raise StopExecution('an excess/unknown command')
        codesection(type)


def literal():
    match look_ahead[1]:
        case 'Yarn_Literal':
            return (look_ahead[0], 'Yarn')
        case 'Numbr_Literal':
            return (look_ahead[0], 'Numbr')
        case 'Noob_Literal':
            return (look_ahead[0], 'Noob')
        case 'Numbar_Literal':
            return (look_ahead[0], 'Numbar')
        case 'Troof_Literal':
            return (look_ahead[0], 'Troof')
        case _:
            raise StopExecution(f'missing literal')


def typecast(type):
    matcht('MAEK')
    head = GetSymTableHead()
    if type == 1:
        global modify_node
        st_ident = look_ahead[0]
        head = GetSymTableHead()
        modify_node = head.lookup_symbol(st_ident)

    arg = modify_node.data_type, modify_node.value
    matchc('Identifier')
    if look_ahead[0] == 'A':
        matcht('A')
        literal_type = look_ahead[0]
        matchc('Type_Literal')
        match literal_type:
            case "NUMBAR":
                new_value = ExplicitArgToNumbar(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Numbar"
                modify_node.value = new_value
            case "NUMBR":
                new_value = ExplicitArgToNumbr(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Numbr"
                modify_node.value = new_value
            case "TROOF":
                new_value = ExplicitArgToTroof(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Troof"
                modify_node.value = new_value
            case "YARN":
                new_value = ExplicitArgToYarn(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Yarn"
                modify_node.value = new_value
            case _:
                raise StopExecution(
                    f'an invalid Literal Type for explicit typecasting')
    elif look_ahead[1] == 'Type_Literal':
        literal_type = look_ahead[0]
        matchc('Type_Literal')
        match literal_type:
            case "NUMBAR":
                new_value = ExplicitArgToNumbar(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Numbar"
                modify_node.value = new_value
            case "NUMBR":
                new_value = ExplicitArgToNumbr(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Numbr"
                modify_node.value = new_value
            case "TROOF":
                new_value = ExplicitArgToTroof(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Troof"
                modify_node.value = new_value
            case "YARN":
                new_value = ExplicitArgToYarn(arg)
                if type == 1:
                    modify_node = head.lookup_symbol("IT")
                modify_node.data_type = "Yarn"
                modify_node.value = new_value
            case _:
                raise StopExecution(
                    f'an invalid Literal Type for explicit typecasting')
    elif look_ahead[1] == 'Identifier':
        raise StopExecution('missing a Literal Type for typecasting')


def assignment():
    global modify_node

    st_ident = look_ahead[0]
    head = GetSymTableHead()

    # continues to normal assignment
    matchc('Identifier')
    if look_ahead[0] == 'IS NOW A':
        modify_node = head.lookup_symbol(st_ident)
        matcht('IS NOW A')
        literal_type = look_ahead[0]
        matchc('Type_Literal')
        arg = modify_node.data_type, modify_node.value
        match literal_type:
            case "NUMBAR":
                new_value = ExplicitArgToNumbar(arg)
                modify_node.data_type = "Numbar"
                modify_node.value = new_value
            case "NUMBR":
                new_value = ExplicitArgToNumbr(arg)
                modify_node.data_type = "Numbr"
                modify_node.value = new_value
            case "TROOF":
                new_value = ExplicitArgToTroof(arg)
                modify_node.data_type = "Troof"
                modify_node.value = new_value
            case "YARN":
                new_value = ExplicitArgToYarn(arg)
                modify_node.data_type = "Yarn"
                modify_node.value = new_value
            case _:
                raise StopExecution(
                    f'an invalid Literal Type for explicit typecasting')

    # typecast
    elif look_ahead[0] == 'R':
        modify_node = head.lookup_symbol(st_ident)
        matcht('R')
        if look_ahead[0] == 'MAEK':
            typecast(0)
            # 1 == Explicit Typecasting (value is assigned to IT, and variable is unmodified in symbol table)
            # 0 == Re-casting (value is reassigned)
        else:
            arg = argument()
            print(arg)
            modify_node.data_type = arg[1]
            modify_node.value = arg[0]

    # standalone var
    else:
        id = head.lookup_symbol(st_ident)
        print(id)
        modify_node.value, modify_node.data_type = id.value, id.data_type
        return


def argument():
    argument_val = look_ahead[0]
    # print("argvalvalavl", argument_val, look_ahead)
    match look_ahead[1]:
        case 'Identifier':
            try:
                id = symtable.lookup_symbol(argument_val)
                print("idhere", id.name, id.value, id.data_type)
                matchc('Identifier')
                return (id.value, id.data_type)
            except:
                raise StopExecution(
                    f'that {argument_val} is not a declared variable')
        case 'Yarn_Literal':
            matchc('Yarn_Literal')
            return (argument_val, "Yarn")
        case 'Numbr_Literal':
            matchc('Numbr_Literal')
            return (argument_val, "Numbr")
        case 'Noob_Literal':
            matchc('Noob_Literal')
            return (argument_val, "Noob")
        case 'Numbar_Literal':
            matchc('Numbar_Literal')
            return (argument_val, 'Numbar')
        case 'Troof_Literal':
            matchc('Troof_Literal')
            return (argument_val, 'Troof')
        case _:
            return expr()


def expr():
    match look_ahead[1]:
        case 'Arithmetic_Operation':
            return (arithmetic_op())
        case 'Boolean_Operation':
            return (boolean_op())
        case 'Comparison_Operation':
            return (comparison_op())
        # case 'Relational_Operation':
        #     return (relational_op())
        case 'Concatenation':
            return (concat())
        case 'Multiple_Arity_Boolean':
            return (multiple_arity_boolean())
        case _:
            raise StopExecution(f'unknown command')


def arithmetic_op():
    arithmetic_operation = look_ahead[0]
    matcht(look_ahead[0])
    arg1 = argument()
    matcht('AN')
    arg2 = argument()

    # implicit typecast for <TROOF> TO <NUMBR>
    if arg1[1] == "Troof":
        arg1 = ImplicitTroofToNumbr(arg1)
    if arg2[1] == "Troof":
        arg2 = ImplicitTroofToNumbr(arg2)

    # implicit typecast for <YARN> TO <NUMBR>
    if arg1[1] == "Yarn":
        arg1 = ImplicitYarnToNumber(arg1)
    if arg2[1] == "Yarn":
        arg2 = ImplicitYarnToNumber(arg2)

    if arg1[1] not in ['Numbr', 'Numbar', '']:
        raise StopExecution("have given an invalid argument previously")
    if arg2[1] not in ['Numbr', 'Numbar', '']:
        raise StopExecution("have given an invalid argument previously")

    match arithmetic_operation:
        case 'SUM OF':
            value = arg1[0] + arg2[0]
        case 'DIFF OF':
            value = arg1[0] - arg2[0]
        case 'PRODUKT OF':
            value = arg1[0] * arg2[0]
        case 'QUOSHUNT OF':
            value = arg1[0] / arg2[0]
        case 'MOD OF':
            value = arg1[0] % arg2[0]
        case 'BIGGR OF':
            value = arg1[0] if arg1[0] > arg2[0] else arg2[0]
        case 'SMALLR OF':
            value = arg1[0] if arg1[0] < arg2[0] else arg2[0]

    data_type = 'Numbar' if "Numbar" in [
        arg1[1], arg2[1]] else 'Numbr'

    print("value:", value)
    return (value, data_type)


def boolean_op():
    if look_ahead[0] == 'NOT':
        matcht('NOT')
        arg = ImplicitArgToTroof(argument())

        match arg[0]:
            case 'FAIL':
                return ('WIN', 'Troof')
            case 'WIN':
                return ('FAIL', 'Troof')

        if arg[1] != 'Troof':
            raise StopExecution(
                "that there was given an invalid argument previously")

    else:
        boolean_operation = look_ahead[0]
        matcht(look_ahead[0])
        arg1 = argument()
        matcht('AN')
        arg2 = argument()

        arg1 = ImplicitArgToTroof(arg1)
        arg2 = ImplicitArgToTroof(arg2)

        match boolean_operation:
            case 'BOTH OF':
                return (('WIN', 'Troof') if (
                    arg1[0] == arg2[0] == 'WIN') else ('FAIL', 'Troof'))
            case 'EITHER OF':
                return (('WIN', 'Troof') if (
                    arg1[0] == 'WIN' or arg2[0] == 'WIN') else ('FAIL', 'Troof'))
            case 'WON OF':
                return (('WIN', 'Troof') if (arg1[0] != arg2[0]) else ('FAIL', 'Troof'))

        if arg1[1] != 'Troof' or arg2[1] != 'Troof':
            raise StopExecution(
                "that there was given an invalid argument previously")


def comparison_op():
    comparison_operation = look_ahead[0]
    matcht(look_ahead[0])
    arg1 = argument()
    matcht('AN')
    if look_ahead[0] in ['BIGGR OF', 'SMALLR OF']:
        return relational_op(comparison_operation, arg1)

    else:
        arg2 = argument()
        # insert implicit typecasting before error msg
        print("comp args", arg1[1], arg2[1])
        if arg1[1] != arg2[1] or (arg1[1] not in ['Numbr', 'Numbar']):
            raise StopExecution(
                "that the arguments given before are not both NUMBRs/NUMBARs")

        match comparison_operation:
            case 'BOTH SAEM':
                return ('WIN', 'Troof') if arg1[0] == arg2[0] else ('FAIL', 'Troof')
            case 'DIFFRINT':
                return ('FAIL', 'Troof') if arg1[0] == arg2[0] else ('WIN', 'Troof')


def relational_op(comparison_operation, arg1):
    relational_operation = look_ahead[0]
    if look_ahead[0] == 'BIGGR OF':
        matcht('BIGGR OF')
    elif look_ahead[0] == 'SMALLR OF':
        matcht('SMALLR OF')

    arg1_v2 = argument()
    matcht('AN')

    print("asdcodeinhereas")
    arg2 = argument()

    print("rel args", arg1, arg1_v2, arg2)
    if arg1_v2[1] != arg2[1] or arg1_v2[1] not in ['Numbr', 'Numbar']:
        raise StopExecution(
            "that the arguments given before are not both NUMBRs/NUMBARs")
    if arg1 != arg1_v2:
        print("asd", arg1, arg1_v2)
        raise StopExecution('wrong use of parameters: <x> <x> <y>')

    print("asdasd", comparison_operation, relational_operation)
    match (comparison_operation, relational_operation):
        case ('BOTH SAEM', 'BIGGR OF'):
            return (
                'WIN', 'Troof') if arg1[0] == arg2[0] or arg1[0] > arg2[0] else ('FAIL', 'Troof')
        case ('BOTH SAEM', 'SMALLR OF'):
            # returns here
            print("return here")
            print((
                'WIN', 'Troof') if arg1[0] == arg2[0] or arg1[0] < arg2[0] else ('FAIL', 'Troof'))
            return (
                'WIN', 'Troof') if arg1[0] == arg2[0] or arg1[0] < arg2[0] else ('FAIL', 'Troof')
        case ('DIFFRINT', 'BIGGR OF'):
            return (
                'WIN', 'Troof') if arg1[0] != arg2[0] and arg1[0] > arg2[0] else ('FAIL', 'Troof')
        case ('DIFFRINT', 'SMALLR OF'):
            return (
                'WIN', 'Troof') if arg1[0] != arg2[0] and arg1[0] < arg2[0] else ('FAIL', 'Troof')

    print("didnt return anything")


def multi_arity(mode):
    arg = ImplicitArgToYarn(
        argument()) if mode == 'concat' else ImplicitArgToTroof(argument())
    print("arg", arg)
    if look_ahead[0] == 'AN':
        matcht('AN')
        arg_addtl = multi_arity(mode)
        match mode:
            case 'concat':
                return arg[0] + arg_addtl[0]
            case 'allof':
                return 'WIN' if arg[0] == arg_addtl[0] == 'WIN' else 'FAIL'
            case 'anyof':
                return 'WIN' if 'WIN' in [arg[0], arg_addtl[0]] else 'FAIL'

    elif look_ahead[1] == 'Identifier':
        raise StopExecution('missing an AN')

    return arg


def concat():
    matcht('SMOOSH')
    value = multi_arity('concat')
    return (value, 'Yarn')


def multiple_arity_boolean():
    if look_ahead[0] == 'ANY OF':
        matcht('ANY OF')
        value = multi_arity('anyof')
        matcht('MKAY')
    elif look_ahead[0] == 'ALL OF':
        matcht('ALL OF')
        value = multi_arity('allof')
        matcht('MKAY')

    return (value, 'Troof')


def output(param_type):  # print
    global modify_node
    global print_args
    print_args.clear()
    if look_ahead[0] == 'VISIBLE':
        matcht('VISIBLE')
        print('printing here...')
        print_output()
        # Put VISIBLE output to Print List
        if param_type == 'Actual':
            output = str(''.join(print_args))
            terminal = GetTerminal()
            terminal.insert(
                tk.END, f'{output}\n'
            )


def print_output():  # print_arg
    arg = argument()
    try:
        arg = ImplicitArgToYarn(arg)
    except:
        raise StopExecution(f' cannot be cast to YARN for VISIBLE')
    print_args.append(arg[0][1:-1])
    if look_ahead[0] == '+':
        matcht('+')
        print_output()


def define_func():
    if look_ahead[0] == 'HOW IZ I':
        matcht('HOW IZ I')
        # function name stored in global list
        head = GetSymTableHead()
        func_name = look_ahead[0]

        # Create symbol table hidden value for function identifier
        fname = head.lookup_symbol(func_name)
        fname.type = "Function"

        # Create new node for Function()
        top = GetFxnHead()
        top.insert_fxn(func_name)
        func_node = top.lookup_fxn(func_name)

        matchc('Identifier')
        if look_ahead[0] == 'YR':
            args = multiple_arity_args("Formal")
            print(args)
            print("WAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
            # Insert all arguments, if any, into function node
            func_node.args = args
        print("all args:", func_node.args)

        # Function lexemes are called
        func_node.lexemes = SearchForFunction(func_name)
        # print(func_node.lexemes)

        func_codesection('', func_name)
        if look_ahead[0] == 'IF U SAY SO':
            matcht('IF U SAY SO')
            # modify_node.value = st_ident
        else:
            raise StopExecution(f'an excess {look_ahead[0]}')


def return_func(param_type):
    global modify_node
    matcht('FOUND YR')
    # If expression has value/parameters have been passed (means this FOUND YR is not in declaration)
    if param_type == 'Actual':
        arg = argument()
        head = GetSymTableHead()
        modify_node = head.lookup_symbol("IT")
        modify_node.data_type = "Yarn"
        modify_node.value = str(arg[0])
    else:
        argument()


def function_call():
    global modify_node
    global look_ahead
    if look_ahead[0] == 'I IZ':
        matcht('I IZ')

        # Search if function exists in the linked list
        func_name = look_ahead[0]
        top = GetFxnHead()
        func = top.lookup_fxn(func_name)

        if func != None:
            print("Function called")
        else:
            raise StopExecution(f'an undeclared function {func_name}')

        matchc('Identifier')

        # Match parameters with formal params if they exist
        if look_ahead[0] == 'YR':
            args = multiple_arity_args("Actual")
            print(args)
            print(func.args)
            print(len(func.args))
            print(len(args))

            # Replace parameter values/data from same function name
            i = 0

            if len(func.args) == len(args):
                try:
                    for formal_param in func.args:
                        head = GetSymTableHead()
                        param_value, param_type = formal_param
                        modify_node = head.lookup_symbol(param_value)

                        modify_node.value = args[i][0]
                        i = i+1
                except:
                    head = GetSymTableHead()
                    modify_node = head.lookup_symbol(func.args[0])
                    modify_node.value = args[0]
            else:
                raise StopExecution(f'parameter mismatch')

        # Get the lexemes of the function with matching name
        mkay = look_ahead  # Stores MKAY if it exists, to be appended
        if mkay[0] != 'MKAY':
            raise StopExecution(
                'wrong format: I IZ <name> YR <parameters> MKAY')
        insert_cnt = 0
        for lex in reversed(func.lexemes):
            tokens.insert(0, lex)
            insert_cnt = insert_cnt + 1
        tokens.insert(insert_cnt, mkay)
        look_ahead = tokens.pop(0)

        func_codesection("Actual", func_name)

        # No Return Statement == Noob
        if func.returned == False:
            head = GetSymTableHead()
            modify_node = head.lookup_symbol("IT")
            modify_node.data_type = "Noob"
            modify_node.value = ''

        matcht('IF U SAY SO')
        matcht('MKAY')


def return_noob(param_type):
    global modify_node
    # If expression has value/parameters have been passed (means this GTFO is not in declaration)
    if param_type == 'Actual':
        head = GetSymTableHead()
        modify_node = head.lookup_symbol("IT")
        modify_node.data_type = "Noob"
        modify_node.value = ''
    matcht('GTFO')
    # else:
    #     if param_type == 'Actual':
    #         head = GetSymTableHead()
    #         modify_node = head.lookup_symbol("IT")
    #         modify_node.data_type = "Noob"
    #         modify_node.value = ''
    #         return


def input(param_type):
    global modify_node

    if look_ahead[0] == 'GIMMEH':
        matcht('GIMMEH')

        if param_type == "Actual":
            input_helper = PauseForInput()
            st_ident = look_ahead[0]
            head = GetSymTableHead()
            modify_node = head.lookup_symbol(st_ident)

            # Check terminal for the next line
            input = GetTerminal()
            window = GetWindow()
            bind_key = input.bind("<Return>", input_helper.get_input)

            window.mainloop()

            input_data = input_helper.return_input()
            input_data = (f'"{input_data}')

            modify_node.value = str(input_data)
            modify_node.data_type = "Yarn"

            print("Input Data:", input_data)

            input.unbind("<Return>", bind_key)

        matchc('Identifier')


def if_then():
    if look_ahead[0] == 'O RLY?':
        matcht('O RLY?')
        matcht('YA RLY')
        condition_flag, troof_data_type = ImplicitArgToTroof(
            (modify_node.value, modify_node.data_type))

        # IF BLOCK RUNS
        if condition_flag == 'WIN':
            codesection('if-else')
            # IF-ELSE BLOCK COMPLETES
            while look_ahead[0] != 'OIC':
                matcht(look_ahead[0])
            matcht(look_ahead[0])
            return

        else:
            # IF BLOCK DOESNT RUN, GOES TO NEXT CONDITIONAL BLOCK
            while look_ahead[0] not in ['MEBBE', 'NO WAI']:
                matcht(look_ahead[0])

        # MEBBE BLOCK
        mebbe_ran = mebbe_block()
        if mebbe_ran:
            while look_ahead[0] != 'OIC':
                matcht(look_ahead[0])

        # ELSE BLOCK RUNS
        else:
            matcht('NO WAI')
            codesection('if-else')

        # IF ELSE STATMENT FINISHES
        matcht('OIC')


def mebbe_block():
    if look_ahead[0] == 'MEBBE':
        matcht('MEBBE')
        condition_flag, troof_data_type = ImplicitArgToTroof(
            expr())
        # MEBBE BLOCK RUNS
        if condition_flag == 'WIN':
            codesection('if-else')
            while look_ahead[0] != 'NO WAI':
                matcht(look_ahead[0])
            return True

        # LOOK FOR NEXT BLOCK
        else:
            while look_ahead[0] not in ['MEBBE', 'NO WAI']:
                matcht(look_ahead[0])
            return mebbe_block()


def switch_case():
    skip_omgwtf = False
    condition_set = (modify_node.value, modify_node.data_type)

    if look_ahead[0] == 'WTF?':
        matcht('WTF?')

        # CHECK OMGs
        skip_omgwtf = omg_block(condition_set)

        # THERE WAS GTFO
        if skip_omgwtf == True:
            while look_ahead[0] != "OIC":
                matcht(look_ahead[0])

        else:
            matcht('OMGWTF')
            codesection('switch')

        # SWITCH CASE FINISHES
        matcht('OIC')


def omg_block(condition_set):
    if look_ahead[0] == 'OMG':
        matcht('OMG')
        omg_literal = literal()
        matcht(look_ahead[0])
        # OMG RUNS
        print("cset", condition_set)
        print("omglit", omg_literal)
        if condition_set == omg_literal:
            codesection('switch')
            # symbolize and of switch
            if look_ahead[0] in ['GTFO', 'OMGWTF']:
                return True
        # OMG DOESNT RUN, SKIP TO NEXT OMG BLOCK
        else:
            while look_ahead[0] not in ['OMG', 'OMGWTF']:
                matcht(look_ahead[0])

            # THEN EXECUTES NEXT OMG BLOCK
        return omg_block(condition_set)


def loop():
    lexemes_in_current_loop = []
    expression_lexeme = []
    head = GetSymTableHead()

    # run through the whole loop...
    if look_ahead[0] == 'IM IN YR':
        line_count = look_ahead[2]
        matcht('IM IN YR')
        loop_label_start = look_ahead[0]
        loop_node = head.lookup_symbol(loop_label_start)
        matchc('Identifier')
        operation = look_ahead[0]
        matcht(look_ahead[0])
        # operation()
        matcht('YR')
        st_ident = look_ahead[0]
        identifier_to_modify = head.lookup_symbol(st_ident)
        matcht(look_ahead[0])
        condition = look_ahead[0]
        matcht(look_ahead[0])
        while look_ahead[2] == line_count:
            expression_lexeme.append(look_ahead)
            matcht(look_ahead[0])

        while look_ahead[0] not in ['GTFO', 'IM OUTTA YR']:
            lexemes_in_current_loop.append(look_ahead)
            matcht(look_ahead[0])
        lexemes_in_current_loop.append(look_ahead)
        matcht(look_ahead[0])

        loop_label_end = look_ahead[0]

        if loop_label_start != loop_label_end:
            raise StopExecution('that loop names are different')

        resulting_arg = execute_expression(expression_lexeme)

        match condition:
            # IF TIL, EXECUTE THE LEXEMES WHILE EXPR IS FAIL
            case 'TIL':
                while resulting_arg[0] == 'FAIL':
                    execute_loop(lexemes_in_current_loop,
                                 identifier_to_modify, operation)
                    resulting_arg = execute_expression(expression_lexeme)

            # IF WILE, EXECUTE THE LEXEMES WHILE EXPR IS WIN
            case 'WILE':
                while resulting_arg[0] == 'WIN':
                    execute_loop(lexemes_in_current_loop,
                                 identifier_to_modify, operation)
                    resulting_arg = execute_expression(expression_lexeme)

        # LOOP FINISHES
        matcht(look_ahead[0])
        # return


def execute_expression(expression_lexeme):
    global tokens
    global look_ahead
    end = ('END', 'END', 0)
    print("EXPR EXECUTED")
    tokens.insert(0, end)
    for lex in reversed(expression_lexeme):
        tokens.insert(0, lex)
    look_ahead = tokens.pop(0)
    print(look_ahead)
    print("tokens inexpr:", tokens)

    while look_ahead[0] != 'END':
        resulting_arg = expr()
    print("RESULTING ARGZ", resulting_arg)
    look_ahead = tokens[0]
    print("beroe return:", tokens)
    print("before returning:", tokens)

    return resulting_arg


# EXECUTE LOOP SHOULD:
# execute lexemes_in_current_loop, update the passed identifier_node, execute the expr based on updated value and return
def execute_loop(lexemes_in_current_loop, identifier_to_modify, operation):
    global look_ahead
    global tokens
    print("LOOP EXECUTED")
    for lex in reversed(lexemes_in_current_loop):
        tokens.insert(0, lex)
    print("tokensinloop:", tokens)
    look_ahead = tokens.pop(0)
    codesection('loop')
    look_ahead = tokens[0]
    print("tokens:", tokens)
    match operation:
        case 'UPPIN':
            identifier_to_modify.value += 1
        case 'NERFIN':
            identifier_to_modify.value -= 1

    print(" >>>>", identifier_to_modify.name,
          identifier_to_modify.value, "<<<<")


# ================================ ACTUAL FUNCTION CALL FOR PARSE ===================================


def parse(lexemes, st, pq, text_widget, app):
    ReadTokens(lexemes)
    global look_ahead
    global symtable
    global functions
    global func_tokens
    global print_queue
    global terminal
    global root
    func_tokens = lexemes.fxntokens
    # print(func_tokens)
    root = app
    terminal = text_widget
    symtable = st
    print_queue = pq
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
