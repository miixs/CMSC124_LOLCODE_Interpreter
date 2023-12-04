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
- no symbol table yet
- no error_handling, done: leading zeroes, undone: spelling mistake
- understand logic mejo spagetthi
- edit GUI
- Lexemes: text widget irregular display when identifying long values, case: "a really really really really long string"
- Syntax: false positive when code is incomplete | working naman pag may spelling error or excess <br/> example "I HAS A ITZ is accepted (missing identifier)"

## FIXES
- GUI edited with customTkinter (install with: pip install customtkinter, pip install customtkinter --upgrade)
![Image of Edited GUI](https://i.imgur.com/pJnujks.png)