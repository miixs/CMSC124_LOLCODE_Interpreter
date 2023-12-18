# 124-ST4L-espino-luneza-tena-project

# gawa nalang din bagong branch if eedit
## tapos merge merge ganon

# NEEDS 
## lexical analyzer
### correct classifications of lexemes

## symbol table
### correct symbol table

LEXICAL ANALYZER<br/>
|<br/>
--- scan code to ignore comments and unnecessary whitespaces<br/>
    |<br/>
    --- analyzes code to make tokens<br/>

SYMBOL TABLE<br/>
|<br/>
--- di ko pa alam ano laman, basta name of variable and value<br/>

## BUGS 
- SYMBOL TABLE WORKING FOUNDATION. PLZ report if may di na-catch
- understand logic mejo spagetthi
- edit GUI
- Lexemes: text widget irregular display when identifying long values, case: "a really really really really long string"
- bugged ang ibang functions, see to it na working ang abstractions: you can freely use raise StopExecution(<insert error msg>) for error handling


## FIXES
- Yarn Literal regex fixed from detecting multiple strings between two ""s in VISIBLE statement (syntax)
- Symbol Table added and modified from dictionary > linked list
- Syntax Analyzer added some functionality for symtable operations
- added global symtable ^
- added global modify_node: pointer to node for editing. Global for scope.
- symbol table now only prints when parse is successful
