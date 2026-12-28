"""Génération de code : transforme l'arbre d'un programme Jack en code VM.

Le Parser donne l'arbre. Il y a une méthode par sorte de nœud de l'arbre.
Chaque méthode écrit le code VM correspondant dans le fichier .vm.

Idée principale : le code d'une expression laisse son résultat en haut de la
pile. Les instructions utilisent ensuite cette valeur.

Utilisation : python3 Generator.py Main.jack (écrit Main.vm à côté)
"""
import os
import sys
import Parser

# segment VM pour chaque sorte de variable
SEGMENT = {'static': 'static', 'field': 'this', 'local': 'local', 'argument': 'argument'}

# * et / n'existent pas dans la VM : ce sont des fonctions de l'OS
OPERATION = {'+': 'add', '-': 'sub', '&': 'and', '|': 'or', '<': 'lt', '>': 'gt', '=': 'eq',
             '*': 'call Math.multiply 2', '/': 'call Math.divide 2'}


class Generator:
    """Écrit le fichier .vm d'une classe Jack.

    Attributs :
        arbre              -- l'arbre de la classe, donné par le Parser
        nameClass          -- le nom de la classe
        vmfile             -- le fichier .vm ouvert en écriture
        symbolClassTable   -- les variables static et field de la classe
        symbolRoutineTable -- les arguments et les variables locales de la
                              subroutine en cours
        routine            -- la subroutine en cours (un nœud de l'arbre)
        cpt                -- compteur, pour fabriquer des étiquettes uniques

    Une ligne d'une table est une variable de l'arbre, plus la clé 'indice' :
    son numéro dans son segment VM.
    """

    def __init__(self, file=None):
        """Construit l'arbre et ouvre le fichier .vm, dans le dossier du .jack."""
        if file is not None:
            self.parser = Parser.Parser(file)
            self.arbre = self.parser.jackclass()
            self.nameClass = self.arbre['name']
            # à côté du .jack : le simulateur veut tous les .vm dans un dossier
            self.vmfile = open(os.path.join(os.path.dirname(file), self.arbre['name'] + '.vm'), "w")
            self.symbolClassTable = []
            self.symbolRoutineTable = []
            self.routine = None
            self.cpt = 0

    def jackclass(self):
        """
            {'line': line, 'col': col, 'type': 'class', 'name': className,
            'varDec': [variable], 'subroutine':[subroutine]}
        """
        for var in self.arbre['varDec']:
            self.variable(var)
        for routine in self.arbre['subroutine']:
            self.subroutine(routine)
        self.vmfile.close()

    def variable(self, var):
        """
        {'line': line, 'col': col, 'name': varName, 'kind': kind, 'type': type}

        Ajoute la variable dans la bonne table. N'écrit pas de code.
        """
        if var['kind'] in ('static', 'field'):
            table = self.symbolClassTable
        else:
            table = self.symbolRoutineTable
        # le numéro est le nombre de variables de la même sorte déjà dans la table
        table.append({**var, 'indice': self.compter(table, var['kind'])})

    def compter(self, table, kind):
        """Retourne le nombre de variables de cette sorte dans la table."""
        return len([var for var in table if var['kind'] == kind])

    def chercher(self, name):
        """Retourne la ligne de la table pour ce nom, ou None.

        On cherche d'abord dans la subroutine : une variable locale cache une
        variable de la classe qui a le même nom.
        """
        for var in self.symbolRoutineTable + self.symbolClassTable:
            if var['name'] == name:
                return var
        return None

    def adresse(self, name, noeud):
        """Retourne la place VM d'une variable, par exemple « local 0 ».

        noeud donne la position, pour le message d'erreur.
        """
        var = self.chercher(name)
        if var is None:
            self.error(f"variable inconnue {name} (line={noeud['line']}, col={noeud['col']})")
        return f"{SEGMENT[var['kind']]} {var['indice']}"

    def write(self, code):
        """Écrit une ligne de code VM."""
        self.vmfile.write(f"    {code}\n")

    def comment(self, texte, noeud):
        """Écrit un commentaire VM, avec la ligne du programme Jack."""
        self.write(f"// {texte} (ligne {noeud['line']})")

    def nextEtiquette(self):
        """Retourne un nouveau numéro, pour des étiquettes uniques dans la classe."""
        self.cpt += 1
        return self.cpt

    def subroutine(self, routine):
        """
        {'line':line, 'col': col,'type': 'constructor'|'function'|'method',
            'return' : 'void| 'int'|'char'|'boolean'|className',
            'name': subroutineName, 'argument': [variable],'local': [variable],
            'instructions' : [instruction]
        """
        self.routine = routine
        # nouvelle table : les variables de la subroutine précédente sont oubliées
        self.symbolRoutineTable = []
        if routine['type'] == 'method':
            # argument 0 est l'objet this : les paramètres commencent donc à 1
            self.variable({'name': 'this', 'kind': 'argument', 'type': self.nameClass})
        for var in routine['argument'] + routine['local']:
            self.variable(var)

        self.vmfile.write(f"// {routine['type']} {self.nameClass}.{routine['name']}\n")
        self.vmfile.write(f"function {self.nameClass}.{routine['name']} {len(routine['local'])}\n")
        if routine['type'] == 'method':
            self.write("// this = argument 0")
            self.write("push argument 0")
            self.write("pop pointer 0")
        elif routine['type'] == 'constructor':
            self.write("// this = un nouvel objet, avec une case par field")
            self.write(f"push constant {self.compter(self.symbolClassTable, 'field')}")
            self.write("call Memory.alloc 1")
            self.write("pop pointer 0")
        self.statements(routine['instructions'])

    def statements(self, instructions):
        """
        [instruction]
        """
        for inst in instructions:
            self.statement(inst)

    def statement(self, inst):
        """
        statement : letStatements|ifStatement|whileStatement|doStatement|returnStatement
        """
        match inst['type']:
            case 'let':
                self.letStatement(inst)
            case 'if':
                self.ifStatement(inst)
            case 'while':
                self.whileStatement(inst)
            case 'do':
                self.doStatement(inst)
            case 'return':
                self.returnStatement(inst)
            case _:
                self.error(f"instruction inconnue {inst['type']}")

    def letStatement(self, inst):
        """
        {'line':line, 'col': col,'type': 'let',
        'variable': varName, 'indice': expression, 'valeur': expression
        """
        adresse = self.adresse(inst['variable'], inst)
        if inst['indice'] is None:
            self.comment(f"let {inst['variable']}", inst)
            self.expression(inst['valeur'])
            self.write(f"pop {adresse}")
        else:
            self.comment(f"let {inst['variable']}[...]", inst)
            self.write(f"push {adresse}")
            self.expression(inst['indice'])
            self.write("add")
            self.expression(inst['valeur'])
            # la valeur peut contenir u[j], qui change aussi pointer 1. On la garde
            # donc dans temp 0, et on règle pointer 1 seulement à la fin
            self.write("pop temp 0")
            self.write("pop pointer 1")
            self.write("push temp 0")
            self.write("pop that 0")

    def ifStatement(self, inst):
        """
        {'line':line, 'col': col,
        'type': 'if', 'condition': expression, 'true': [instruction],
        'false': [instruction]}
        """
        n = self.nextEtiquette()
        self.comment("if", inst)
        self.expression(inst['condition'])
        self.write(f"if-goto IF_TRUE{n}")
        self.write(f"goto IF_FALSE{n}")
        self.write(f"label IF_TRUE{n}")
        self.statements(inst['true'])
        if inst['false']:
            # après la partie vraie, on saute par-dessus la partie else
            self.write(f"goto IF_END{n}")
            self.write(f"label IF_FALSE{n}")
            self.statements(inst['false'])
            self.write(f"label IF_END{n}")
        else:
            self.write(f"label IF_FALSE{n}")

    def whileStatement(self, inst):
        """
        {'line':line, 'col': col,
        'type': 'while', 'condition': expression,
        'instructions': [instruction]}
        """
        n = self.nextEtiquette()
        self.comment("while", inst)
        self.write(f"label WHILE_EXP{n}")
        self.expression(inst['condition'])
        # on sort de la boucle si la condition est fausse
        self.write("not")
        self.write(f"if-goto WHILE_END{n}")
        self.statements(inst['instructions'])
        self.write(f"goto WHILE_EXP{n}")
        self.write(f"label WHILE_END{n}")

    def doStatement(self, inst):
        """
        {'line':line, 'col': col,
        'type': 'do', 'classvar': className ou varName,
        'name': subroutineName, 'argument': [expression]}
        """
        self.comment(f"do {inst['name']}", inst)
        self.subroutineCall(inst)
        # une fonction retourne toujours une valeur : ici, on la jette
        self.write("pop temp 0")

    def returnStatement(self, inst):
        """
        {'line':line, 'col': col, 'type': 'return', 'valeur': expression}
        """
        self.comment("return", inst)
        if inst['valeur'] is None:
            # la VM veut toujours une valeur de retour, même pour void
            self.write("push constant 0")
        else:
            self.expression(inst['valeur'])
        self.write("return")

    def expression(self, exp):
        """
        [term op ...]
            avec op : '+'|'-'|'*'|'/'|'&'|'|'|'<'|'>'|'='

        De gauche à droite : a + b * c est calculé comme (a + b) * c.
        """
        self.term(exp[0])
        # exp[1::2] = les opérateurs, exp[2::2] = les termes qui les suivent
        for op, terme in zip(exp[1::2], exp[2::2]):
            self.term(terme)
            self.write(OPERATION[op])

    def term(self, t):
        """
        {'line':line, 'col': col,
        'type': 'int'| 'string'| 'constant'| 'varName'|'call'| 'expression'|'-'|'~',
         'indice':expression, 'subroutineCall': subroutineCall}
        """
        match t['type']:
            case 'int':
                if int(t['valeur']) > 32767:
                    self.error(f"entier trop grand {t['valeur']} (line={t['line']}, col={t['col']})")
                self.write(f"push constant {t['valeur']}")
            case 'string':
                self.string(t['valeur'])
            case 'constant':
                self.constant(t['valeur'])
            case 'varName':
                self.write(f"push {self.adresse(t['name'], t)}")
                if t['indice'] is not None:
                    # adresse de la case = début du tableau + indice
                    self.expression(t['indice'])
                    self.write("add")
                    self.write("pop pointer 1")
                    self.write("push that 0")
            case 'call':
                self.subroutineCall(t['subroutineCall'])
            case 'expression':
                self.expression(t['valeur'])
            case '-':
                self.term(t['valeur'])
                self.write("neg")
            case '~':
                self.term(t['valeur'])
                self.write("not")
            case _:
                self.error(f"terme inconnu {t['type']}")

    def string(self, texte):
        """Construit une chaîne : String.new, puis appendChar par caractère.

        appendChar retourne la chaîne : elle reste donc en haut de la pile.
        """
        self.write(f"// chaîne de {len(texte)} caractères")
        self.write(f"push constant {len(texte)}")
        self.write("call String.new 1")
        for c in texte:
            # ord donne le code du caractère, par exemple 65 pour A
            self.write(f"push constant {ord(c)}")
            self.write("call String.appendChar 2")

    def constant(self, valeur):
        """Empile true, false, null ou this."""
        if valeur == 'this':
            self.write("push pointer 0")
        else:
            self.write("push constant 0")
            if valeur == 'true':
                # vrai = -1 : tous les bits à 1
                self.write("not")

    def subroutineCall(self, call):
        """
        {'line':line, 'col': col, 'classvar': className ou varName,
        'name': subroutineName, 'argument': [expression]}

        Trois cas :
            m(...)      méthode de l'objet courant : on empile this
            x.m(...)    x est une variable : méthode de l'objet x, on empile x
            C.f(...)    C est une classe : on n'empile pas d'objet
        """
        n = len(call['argument'])
        if call['classvar'] is None:
            if self.routine['type'] == 'function':
                # une function n'a pas d'objet courant
                self.error(f"méthode {call['name']} appelée sans objet (line={call['line']}, col={call['col']})")
            classe = self.nameClass
            self.write("push pointer 0")
            n += 1
        else:
            var = self.chercher(call['classvar'])
            if var is None:
                classe = call['classvar']
            else:
                # la classe de l'objet est le type de la variable
                classe = var['type']
                self.write(f"push {self.adresse(call['classvar'], call)}")
                n += 1
        for exp in call['argument']:
            self.expression(exp)
        self.write(f"call {classe}.{call['name']} {n}")

    def error(self, message=''):
        """Affiche l'erreur et arrête le programme."""
        print(f"SyntaxError: {message}")
        exit()


if __name__ == '__main__':
    file = sys.argv[1]
    print('-----debut')
    generator = Generator(file)
    generator.jackclass()
    print('-----fin')
