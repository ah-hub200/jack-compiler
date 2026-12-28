"""Analyse syntaxique : construit l'arbre simplifié d'un programme Jack.

Même analyse que ParserXML.py : une méthode par règle de la grammaire. Mais ici,
chaque méthode retourne un morceau de l'arbre au lieu d'écrire du XML.

Une chose (classe, instruction, terme) est un dictionnaire. Une suite de choses
est une liste. Les mots inutiles pour la suite ({ } ( ) ;) ne sont pas gardés.
Chaque dictionnaire contient aussi 'line' et 'col', pour les messages d'erreur.

Utilisation : python3 Parser.py Main.jack (écrit Main.dot, le dessin de l'arbre)
"""

import sys
import Lexer
import todot

OP = ('+', '-', '*', '/', '&', '|', '<', '>', '=')
UNARY_OP = ('-', '~')
KEYWORD_CONSTANT = ('true', 'false', 'null', 'this')


class Parser:
    """Lit un fichier .jack et construit son arbre.

    Attributs :
        lexer -- donne les mots (tokens) du programme
    """

    def __init__(self, file):
        """Crée le Lexer."""
        self.lexer = Lexer.Lexer(file)

    def jackclass(self):
        """
        class: 'class' className '{' classVarDec* subroutineDec* '}'

        Retourne {'type': 'class', 'name': className, 'varDec': [variable],
        'subroutine': [subroutine]}
        """
        position = self.position()
        self.process('class')
        name = self.className()
        self.process('{')
        varDec = []
        while self.isToken('static', 'field'):
            # += car une déclaration peut donner plusieurs variables
            varDec += self.classVarDec()
        subroutine = []
        while self.isToken('constructor', 'function', 'method'):
            subroutine.append(self.subroutineDec())
        self.process('}')
        return {**position, 'type': 'class', 'name': name,
                'varDec': varDec, 'subroutine': subroutine}

    def classVarDec(self):
        """
        classVarDec: ('static'| 'field') type varName (',' varName)* ';'

        Retourne [variable] : une variable par nom.
        """
        kind = self.processOneOf('static', 'field')
        return self._variables(kind)

    def _variables(self, kind):
        """Lit la fin d'une déclaration : type varName (',' varName)* ';'.

        Partie commune à classVarDec et varDec. Retourne [variable].
        """
        type = self.type()
        variables = [self._variable(kind, type)]
        while self.isToken(','):
            self.process(',')
            variables.append(self._variable(kind, type))
        self.process(';')
        return variables

    def _variable(self, kind, type):
        """Lit un nom et retourne {'name': varName, 'kind': kind, 'type': type}."""
        position = self.position()
        return {**position, 'name': self.varName(), 'kind': kind, 'type': type}

    def type(self):
        """
        type: 'int'|'char'|'boolean'|className

        Retourne le nom du type (une chaîne).
        """
        if self.isToken('int', 'char', 'boolean'):
            return self.processOneOf('int', 'char', 'boolean')
        else:
            return self.className()

    def subroutineDec(self):
        """
        subroutineDec: ('constructor'| 'function'|'method') ('void'|type)
        subroutineName '(' parameterList ')' subroutineBody

        Retourne {'type': 'constructor'|'function'|'method', 'return': type,
        'name': subroutineName, 'argument': [variable], 'local': [variable],
        'instructions': [instruction]}
        """
        position = self.position()
        type = self.processOneOf('constructor', 'function', 'method')
        if self.isToken('void'):
            retour = self.processOneOf('void')
        else:
            retour = self.type()
        name = self.subroutineName()
        self.process('(')
        argument = self.parameterList()
        self.process(')')
        local, instructions = self.subroutineBody()
        return {**position, 'type': type, 'return': retour, 'name': name,
                'argument': argument, 'local': local, 'instructions': instructions}

    def parameterList(self):
        """
        parameterList: ((type varName) (',' type varName)*)?

        Retourne [variable], de sorte 'argument'.
        """
        parametres = []
        # la liste peut être vide : dans ce cas, le mot suivant est ')'
        if not self.isToken(')'):
            parametres.append(self._variable('argument', self.type()))
            while self.isToken(','):
                self.process(',')
                parametres.append(self._variable('argument', self.type()))
        return parametres

    def subroutineBody(self):
        """
        subroutineBody: '{' varDec* statements '}'

        Retourne deux listes : [variable], [instruction].
        """
        self.process('{')
        local = []
        while self.isToken('var'):
            local += self.varDec()
        instructions = self.statements()
        self.process('}')
        return local, instructions

    def varDec(self):
        """
        varDec: 'var' type varName (',' varName)* ';'

        Retourne [variable], de sorte 'local' (le nom du segment VM).
        """
        self.process('var')
        return self._variables('local')

    def className(self):
        """
        className: identifier
        """
        return self.processType('identifier')

    def subroutineName(self):
        """
        subroutineName: identifier
        """
        return self.processType('identifier')

    def varName(self):
        """
        varName: identifier
        """
        return self.processType('identifier')

    def statements(self):
        """
        statements : statements*

        Retourne [instruction].
        """
        instructions = []
        while self.isToken('let', 'if', 'while', 'do', 'return'):
            instructions.append(self.statement())
        return instructions

    def statement(self):
        """
        statement : letStatements|ifStatement|whileStatement|doStatement|returnStatement
        """
        # le premier mot suffit pour connaître l'instruction
        token = self.lexer.look()
        match token['token'] if token is not None else None:
            case 'let':
                return self.letStatement()
            case 'if':
                return self.ifStatement()
            case 'while':
                return self.whileStatement()
            case 'do':
                return self.doStatement()
            case 'return':
                return self.returnStatement()
            case _:
                self.error(token)

    def letStatement(self):
        """
        letStatement : 'let' varName ('[' expression ']')? '=' expression ';'

        Retourne {'type': 'let', 'variable': varName,
        'indice': expression ou None, 'valeur': expression}
        """
        position = self.position()
        self.process('let')
        variable = self.varName()
        indice = self._indice()
        self.process('=')
        valeur = self.expression()
        self.process(';')
        return {**position, 'type': 'let', 'variable': variable,
                'indice': indice, 'valeur': valeur}

    def _indice(self):
        """Lit ('[' expression ']')? et retourne l'expression, ou None.

        None veut dire : c'est une simple variable, pas une case de tableau.
        """
        indice = None
        if self.isToken('['):
            self.process('[')
            indice = self.expression()
            self.process(']')
        return indice

    def ifStatement(self):
        """
        ifStatement : 'if' '(' expression ')' '{' statements '}' ('else' '{' statements '}')?

        Retourne {'type': 'if', 'condition': expression, 'true': [instruction],
        'false': [instruction]}. Sans else, 'false' est la liste vide.
        """
        position = self.position()
        self.process('if')
        self.process('(')
        condition = self.expression()
        self.process(')')
        self.process('{')
        vrai = self.statements()
        self.process('}')
        faux = []
        if self.isToken('else'):
            self.process('else')
            self.process('{')
            faux = self.statements()
            self.process('}')
        return {**position, 'type': 'if', 'condition': condition,
                'true': vrai, 'false': faux}

    def whileStatement(self):
        """
        whileStatement : 'while' '(' expression ')' '{' statements '}'

        Retourne {'type': 'while', 'condition': expression,
        'instructions': [instruction]}
        """
        position = self.position()
        self.process('while')
        self.process('(')
        condition = self.expression()
        self.process(')')
        self.process('{')
        instructions = self.statements()
        self.process('}')
        return {**position, 'type': 'while', 'condition': condition,
                'instructions': instructions}

    def doStatement(self):
        """
        doStatement : 'do' subroutineCall ';'

        Retourne {'type': 'do', 'classvar': className ou varName ou None,
        'name': subroutineName, 'argument': [expression]}
        """
        position = self.position()
        self.process('do')
        appel = self.subroutineCall()
        self.process(';')
        # on reprend les clés de l'appel, avec la position du mot do
        return {**appel, **position, 'type': 'do'}

    def returnStatement(self):
        """
        returnStatement : 'return' expression? ';'

        Retourne {'type': 'return', 'valeur': expression ou None}
        """
        position = self.position()
        self.process('return')
        valeur = None
        if not self.isToken(';'):
            valeur = self.expression()
        self.process(';')
        return {**position, 'type': 'return', 'valeur': valeur}

    def expression(self):
        """
        expression : term (op term)*

        Retourne une liste : [term, op, term, op, term ...]
        """
        expression = [self.term()]
        while self.isToken(*OP):
            expression.append(self.op())
            expression.append(self.term())
        return expression

    def term(self):
        """
        term : integerConstant|stringConstant|keywordConstant
                |varName|varName '[' expression ']'|subroutineCall
                | '(' expression ')' | unaryOp term

        Retourne un dictionnaire. Selon 'type', il contient aussi :
            'int', 'string', 'constant' : 'valeur' (une chaîne)
            'varName'                   : 'name', 'indice' (expression ou None)
            'call'                      : 'subroutineCall'
            'expression'                : 'valeur' (une expression)
            '-', '~'                    : 'valeur' (un terme)
        """
        position = self.position()
        token = self.lexer.look()
        if token['type'] == 'IntegerConstant':
            return {**position, 'type': 'int', 'valeur': self.processType('IntegerConstant')}
        elif token['type'] == 'StringConstant':
            # [1:-1] enlève les guillemets
            return {**position, 'type': 'string', 'valeur': self.processType('StringConstant')[1:-1]}
        elif self.isToken(*KEYWORD_CONSTANT):
            return {**position, 'type': 'constant', 'valeur': self.KeywordConstant()}
        elif self.isToken('('):
            self.process('(')
            valeur = self.expression()
            self.process(')')
            return {**position, 'type': 'expression', 'valeur': valeur}
        elif self.isToken(*UNARY_OP):
            op = self.unaryOp()
            return {**position, 'type': op, 'valeur': self.term()}
        elif token['type'] == 'identifier':
            # x, x[...], x(...) et x.f(...) commencent tous par un nom :
            # il faut regarder le deuxième mot pour choisir
            suivant = self.lexer.look2()
            if suivant is not None and suivant['token'] in ('(', '.'):
                return {**position, 'type': 'call', 'subroutineCall': self.subroutineCall()}
            else:
                name = self.varName()
                return {**position, 'type': 'varName', 'name': name, 'indice': self._indice()}
        else:
            self.error(token)

    def subroutineCall(self):
        """
        subroutineCall : subroutineName '(' expressionList ')'
                | (className|varName) '.' subroutineName '(' expressionList ')'
        Attention : l'analyse syntaxique ne peut pas distingué className et varName.
            Nous utiliserons la clé 'classvar' pour (className|varName)

        Retourne {'classvar': className ou varName ou None,
        'name': subroutineName, 'argument': [expression]}
        """
        position = self.position()
        classvar = None
        suivant = self.lexer.look2()
        if suivant is not None and suivant['token'] == '.':
            classvar = self.processType('identifier')
            self.process('.')
        name = self.subroutineName()
        self.process('(')
        argument = self.expressionList()
        self.process(')')
        return {**position, 'classvar': classvar, 'name': name, 'argument': argument}

    def expressionList(self):
        """
        expressionList : (expression (',' expression)*)?

        Retourne [expression].
        """
        expressions = []
        # la liste peut être vide : dans ce cas, le mot suivant est ')'
        if not self.isToken(')'):
            expressions.append(self.expression())
            while self.isToken(','):
                self.process(',')
                expressions.append(self.expression())
        return expressions

    def op(self):
        """
        op : '+'|'-'|'*'|'/'|'&'|'|'|'<'|'>'|'='
        """
        return self.processOneOf(*OP)

    def unaryOp(self):
        """
        unaryop : '-'|'~'
        """
        return self.processOneOf(*UNARY_OP)

    def KeywordConstant(self):
        """
        KeyWordConstant : 'true'|'false'|'null'|'this'
        """
        return self.processOneOf(*KEYWORD_CONSTANT)

    def position(self):
        """Retourne la position du mot courant : {'line': ..., 'col': ...}."""
        token = self.lexer.look()
        if token is None:
            self.error(token)
        return {'line': token['line'], 'col': token['col']}

    def isToken(self, *mots):
        """Retourne True si le mot courant est dans la liste. N'avance pas.

        Une chaîne garde ses guillemets : "class" n'est pas le mot class.
        """
        token = self.lexer.look()
        return token is not None and token['token'] in mots

    def process(self, str):
        """Lit le mot str et retourne le token. Si c'est un autre mot : erreur."""
        token = self.lexer.next()
        if (token is not None and token['token'] == str):
            return token
        else:
            self.error(token)

    def processOneOf(self, *mots):
        """Lit un des mots de la liste et le retourne (une chaîne), sinon erreur."""
        if self.isToken(*mots):
            return self.lexer.next()['token']
        else:
            self.error(self.lexer.look())

    def processType(self, type):
        """Lit un mot de ce type et le retourne (une chaîne), sinon erreur."""
        token = self.lexer.look()
        if token is not None and token['type'] == type:
            return self.lexer.next()['token']
        else:
            self.error(token)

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
    parser = Parser(file)
    arbre = parser.jackclass()
    todot = todot.Todot(file)
    todot.todot(arbre)
    print('-----fin')
