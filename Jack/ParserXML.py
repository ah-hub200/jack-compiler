"""Analyse syntaxique : écrit la structure d'un programme Jack en XML.

Il y a une méthode par règle de la grammaire. Chaque méthode lit les mots
attendus et appelle les méthodes des autres règles.

Dans les docstrings : ( )* veut dire « 0 ou plusieurs fois », ( )? veut dire
« 0 ou 1 fois », et | veut dire « ou ».

Utilisation : python3 ParserXML.py Main.jack (écrit Main.xml à côté)
"""

import sys
import Lexer

OP = ('+', '-', '*', '/', '&', '|', '<', '>', '=')
UNARY_OP = ('-', '~')
KEYWORD_CONSTANT = ('true', 'false', 'null', 'this')


class ParserXML:
    """Lit un fichier .jack et écrit le fichier .xml.

    Attributs :
        lexer -- donne les mots (tokens) du programme
        xml   -- le fichier .xml ouvert en écriture
    """

    def __init__(self, file):
        """Crée le Lexer et ouvre le fichier .xml (Main.jack -> Main.xml)."""
        self.lexer = Lexer.Lexer(file)
        self.xml = open(file[0:-5] + ".xml", "w", encoding="utf-8")
        self.xml.write('<?xml version="1.0" encoding="UTF-8"?>\n')

    def jackclass(self):
        """
        class: 'class' className '{' classVarDec* subroutineDec* '}'
        """
        self.xml.write(f"""<class>\n""")
        self.process('class')
        self.className()
        self.process('{')
        while self.isToken('static', 'field'):
            self.classVarDec()
        while self.isToken('constructor', 'function', 'method'):
            self.subroutineDec()
        self.process('}')
        self.xml.write(f"""</class>\n""")

    def classVarDec(self):
        """
        classVarDec: ('static'| 'field') type varName (',' varName)* ';'
        """
        self.xml.write(f"""<classVarDec>\n""")
        self.processOneOf('static', 'field')
        self.type()
        self.varName()
        while self.isToken(','):
            self.process(',')
            self.varName()
        self.process(';')
        self.xml.write(f"""</classVarDec>\n""")

    def type(self):
        """
        type: 'int'|'char'|'boolean'|className
        """
        self.xml.write(f"""<type>\n""")
        if self.isToken('int', 'char', 'boolean'):
            self.processOneOf('int', 'char', 'boolean')
        else:
            self.className()
        self.xml.write(f"""</type>\n""")

    def subroutineDec(self):
        """
        subroutineDec: ('constructor'| 'function'|'method') ('void'|type)
        subroutineName '(' parameterList ')' subroutineBody
        """
        self.xml.write(f"""<subroutineDec>\n""")
        self.processOneOf('constructor', 'function', 'method')
        if self.isToken('void'):
            self.process('void')
        else:
            self.type()
        self.subroutineName()
        self.process('(')
        self.parameterList()
        self.process(')')
        self.subroutineBody()
        self.xml.write(f"""</subroutineDec>\n""")

    def parameterList(self):
        """
        parameterList: ((type varName) (',' type varName)*)?
        """
        self.xml.write(f"""<parameterList>\n""")
        # la liste peut être vide : dans ce cas, le mot suivant est ')'
        if not self.isToken(')'):
            self.type()
            self.varName()
            while self.isToken(','):
                self.process(',')
                self.type()
                self.varName()
        self.xml.write(f"""</parameterList>\n""")

    def subroutineBody(self):
        """
        subroutineBody: '{' varDec* statements '}'
        """
        self.xml.write(f"""<subroutineBody>\n""")
        self.process('{')
        while self.isToken('var'):
            self.varDec()
        self.statements()
        self.process('}')
        self.xml.write(f"""</subroutineBody>\n""")

    def varDec(self):
        """
        varDec: 'var' type varName (',' varName)* ';'
        """
        self.xml.write(f"""<varDec>\n""")
        self.process('var')
        self.type()
        self.varName()
        while self.isToken(','):
            self.process(',')
            self.varName()
        self.process(';')
        self.xml.write(f"""</varDec>\n""")

    def className(self):
        """
        className: identifier
        """
        self.xml.write(f"""<className>""")
        self.processType('identifier')
        self.xml.write(f"""</className>""")

    def subroutineName(self):
        """
        subroutineName: identifier
        """
        self.xml.write(f"""<subroutineName>""")
        self.processType('identifier')
        self.xml.write(f"""</subroutineName>""")

    def varName(self):
        """
        varName: identifier
        """
        self.xml.write(f"""<varName>\n""")
        self.processType('identifier')
        self.xml.write(f"""</varName>\n""")

    def statements(self):
        """
        statements : statements*
        """
        self.xml.write(f"""<statements>\n""")
        while self.isToken('let', 'if', 'while', 'do', 'return'):
            self.statement()
        self.xml.write(f"""</statements>\n""")

    def statement(self):
        """
        statement : letStatements|ifStatement|whileStatement|doStatement|returnStatement
        """
        self.xml.write(f"""<statement>\n""")
        # le premier mot suffit pour connaître l'instruction
        token = self.lexer.look()
        match token['token'] if token is not None else None:
            case 'let':
                self.letStatement()
            case 'if':
                self.ifStatement()
            case 'while':
                self.whileStatement()
            case 'do':
                self.doStatement()
            case 'return':
                self.returnStatement()
            case _:
                self.error(token)
        self.xml.write(f"""</statement>\n""")

    def letStatement(self):
        """
        letStatement : 'let' varName ('[' expression ']')? '=' expression ';'
        """
        self.xml.write(f"""<letStatement>\n""")
        self.process('let')
        self.varName()
        # let t[i] = ... : une case de tableau
        if self.isToken('['):
            self.process('[')
            self.expression()
            self.process(']')
        self.process('=')
        self.expression()
        self.process(';')
        self.xml.write(f"""</letStatement>\n""")

    def ifStatement(self):
        """
        ifStatement : 'if' '(' expression ')' '{' statements '}' ('else' '{' statements '}')?
        """
        self.xml.write(f"""<ifStatement>\n""")
        self.process('if')
        self.process('(')
        self.expression()
        self.process(')')
        self.process('{')
        self.statements()
        self.process('}')
        if self.isToken('else'):
            self.process('else')
            self.process('{')
            self.statements()
            self.process('}')
        self.xml.write(f"""</ifStatement>\n""")

    def whileStatement(self):
        """
        whileStatement : 'while' '(' expression ')' '{' statements '}'
        """
        self.xml.write(f"""<whileStatement>\n""")
        self.process('while')
        self.process('(')
        self.expression()
        self.process(')')
        self.process('{')
        self.statements()
        self.process('}')
        self.xml.write(f"""</whileStatement>\n""")

    def doStatement(self):
        """
        doStatement : 'do' subroutineCall ';'
        """
        self.xml.write(f"""<doStatement>\n""")
        self.process('do')
        self.subroutineCall()
        self.process(';')
        self.xml.write(f"""</doStatement>\n""")

    def returnStatement(self):
        """
        returnStatement : 'return' expression? ';'
        """
        self.xml.write(f"""<returnStatement>\n""")
        self.process('return')
        if not self.isToken(';'):
            self.expression()
        self.process(';')
        self.xml.write(f"""</returnStatement>\n""")

    def expression(self):
        """
        expression : term (op term)*
        """
        self.xml.write(f"""<expression>\n""")
        self.term()
        while self.isToken(*OP):
            self.op()
            self.term()
        self.xml.write(f"""</expression>\n""")

    def term(self):
        """
        term : integerConstant|stringConstant|keywordConstant
                |varName|varName '[' expression ']'|subroutineCall
                | '(' expression ')' | unaryOp term
        """
        self.xml.write(f"""<term>\n""")
        token = self.lexer.look()
        if token is None:
            self.error(token)
        if token['type'] in ('IntegerConstant', 'StringConstant'):
            self.processType(token['type'])
        elif self.isToken(*KEYWORD_CONSTANT):
            self.KeywordConstant()
        elif self.isToken('('):
            self.process('(')
            self.expression()
            self.process(')')
        elif self.isToken(*UNARY_OP):
            self.unaryOp()
            self.term()
        elif token['type'] == 'identifier':
            # x, x[...], x(...) et x.f(...) commencent tous par un nom :
            # il faut regarder le deuxième mot pour choisir
            suivant = self.lexer.look2()
            if suivant is not None and suivant['token'] in ('(', '.'):
                self.subroutineCall()
            else:
                self.varName()
                if self.isToken('['):
                    self.process('[')
                    self.expression()
                    self.process(']')
        else:
            self.error(token)
        self.xml.write(f"""</term>\n""")

    def subroutineCall(self):
        """
        subroutineCall : subroutineName '(' expressionList ')'
                | (className|varName) '.' subroutineName '(' expressionList ')'
        Attention : l'analyse syntaxique ne peut pas distingué className et varName.
            Nous utiliserons la balise <classvarName> pour (className|varName)
        """
        self.xml.write(f"""<subroutineCall>\n""")
        suivant = self.lexer.look2()
        if suivant is not None and suivant['token'] == '.':
            self.xml.write(f"""<classvarName>""")
            self.processType('identifier')
            self.xml.write(f"""</classvarName>\n""")
            self.process('.')
        self.subroutineName()
        self.process('(')
        self.expressionList()
        self.process(')')
        self.xml.write(f"""</subroutineCall>\n""")

    def expressionList(self):
        """
        expressionList : (expression (',' expression)*)?
        """
        self.xml.write(f"""<expressionList>\n""")
        # la liste peut être vide : dans ce cas, le mot suivant est ')'
        if not self.isToken(')'):
            self.expression()
            while self.isToken(','):
                self.process(',')
                self.expression()
        self.xml.write(f"""</expressionList>\n""")

    def op(self):
        """
        op : '+'|'-'|'*'|'/'|'&'|'|'|'<'|'>'|'='
        """
        self.xml.write(f"""<op>\n""")
        self.processOneOf(*OP)
        self.xml.write(f"""</op>\n""")

    def unaryOp(self):
        """
        unaryop : '-'|'~'
        """
        self.xml.write(f"""<unaryop>\n""")
        self.processOneOf(*UNARY_OP)
        self.xml.write(f"""</unaryop>\n""")

    def KeywordConstant(self):
        """
        KeyWordConstant : 'true'|'false'|'null'|'this'
        """
        self.xml.write(f"""<KeyWordConstant>\n""")
        self.processOneOf(*KEYWORD_CONSTANT)
        self.xml.write(f"""</KeyWordConstant>\n""")

    def isToken(self, *mots):
        """Retourne True si le mot courant est dans la liste. N'avance pas.

        Une chaîne garde ses guillemets : "class" n'est pas le mot class.
        """
        token = self.lexer.look()
        return token is not None and token['token'] in mots

    def process(self, str):
        """Lit le mot str et l'écrit en XML. Si c'est un autre mot : erreur."""
        self.processOneOf(str)

    def processOneOf(self, *mots):
        """Lit un des mots de la liste et l'écrit en XML, sinon erreur."""
        if self.isToken(*mots):
            self.writeToken(self.lexer.next())
        else:
            self.error(self.lexer.look())

    def processType(self, type):
        """Lit un mot de ce type (identifier, ...) et l'écrit en XML, sinon erreur."""
        token = self.lexer.look()
        if token is not None and token['type'] == type:
            self.writeToken(self.lexer.next())
        else:
            self.error(token)

    def writeToken(self, token):
        """Écrit un mot entre deux balises : <type>mot</type>."""
        # < > & ont un sens spécial en XML. & est remplacé en premier, sinon on
        # changerait aussi le & de &lt;
        texte = token['token'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        self.xml.write(f"""<{token['type']}>{texte}</{token['type']}>\n""")

    def error(self, token):
        """Affiche l'erreur avec sa position et arrête le programme."""
        if token is None:
            print("Syntax error: end of file")
        else:
            print(f"SyntaxError (line={token['line']}, col={token['col']}): {token['token']}")
        exit()


if __name__ == "__main__":
    file = sys.argv[1]
    print('-----debut')
    parser = ParserXML(file)
    parser.jackclass()
    print('-----fin')
