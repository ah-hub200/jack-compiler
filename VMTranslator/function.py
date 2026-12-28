"""Traduction des commandes de fonction : Function, Call et return.

Pile pendant l'exécution de f, appelée avec n arguments :

    ARG -> argument 0 ... argument n-1
           adresse de retour
           LCL, ARG, THIS et THAT de l'appelant
    LCL -> local 0 ... local k-1
    SP  -> première case libre
"""

class Function:
    """Traduit les commandes de fonction en assembleur Hack.

    Attributs :
        cpt      -- compteur, pour fabriquer des étiquettes uniques
        nomClass -- nom du fichier .vm sans l'extension
    """

    def __init__(self,nomClass):
        """Garde le nom du fichier et met le compteur à 0."""
        self.cpt = 0
        self.nomClass = nomClass

    def nextEtiquette(self):
        """Retourne une nouvelle adresse de retour : nomClass$ret.1, nomClass$ret.2, ...

        Le mot « ret » évite d'avoir la même étiquette que arith.py (nomClass$1).
        """
        self.cpt += 1
        return self.nomClass + "$ret." + str(self.cpt)


    def asm(self, command):
        """Retourne l'assembleur de la commande.

        Le Generator appelle cette méthode. Elle choisit la bonne traduction
        selon le type de la commande.
        """
        type = command['type']
        match type:
            case 'Call':
                return self._commandcall(command)
            case 'Function':
                return self._commandfunction(command)
            case 'return':
                return self._commandreturn(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()

    def _empilerD(self):
        """Retourne les 5 lignes qui empilent la valeur de D."""
        return """\t@SP
\tA=M
\tM=D
\t@SP
\tM=M+1
"""

    def _commandcall(self, command):
        """Traduit « Call f n » : appelle f avec n arguments.

        Les n arguments sont déjà sur la pile. On ajoute 5 valeurs, pour pouvoir
        tout remettre en place au retour : l'adresse de retour, LCL, ARG, THIS
        et THAT. Puis on saute à f.
        """
        f = command['function']
        n = command['parameter']
        retour = self.nextEtiquette()
        # l'adresse de retour est une étiquette : sa valeur est dans A, pas dans M
        code = f"""\t// call {f} {n}
\t// empiler l'adresse de retour
\t@{retour}
\tD=A
{self._empilerD()}"""
        for registre in ['LCL', 'ARG', 'THIS', 'THAT']:
            code += f"""\t// empiler {registre}
\t@{registre}
\tD=M
{self._empilerD()}"""
        # ARG = SP - 5 - n : on passe les 5 valeurs et les n arguments
        return code + f"""\t// ARG = SP - 5 - {n}
\t@SP
\tD=M
\t@{5 + int(n)}
\tD=D-A
\t@ARG
\tM=D
\t// LCL = SP
\t@SP
\tD=M
\t@LCL
\tM=D
\t// goto {f}
\t@{f}
\t0;JMP
({retour})
"""

    def _commandfunction(self, command):
        """Traduit « Function f k » : début de la fonction f.

        On déclare l'étiquette de f, puis on empile k fois 0. Ces k cases sont
        les variables locales, car call a mis LCL = SP juste avant.
        """
        f = command['function']
        k = command['parameter']
        code = f"""\t// function {f} {k}
({f})
"""
        for i in range(int(k)):
            code += f"""\t// local {i} = 0
\t@SP
\tA=M
\tM=0
\t@SP
\tM=M+1
"""
        return code

    def _commandreturn(self, command):
        """Traduit « return » : fin de la fonction.

        On donne le résultat à l'appelant, on restaure ses registres, puis on
        saute à l'adresse de retour. R13 (FRAME) et R14 (RET) sont des variables
        temporaires.
        """
        # RET est lu avant d'écrire le résultat : si la fonction n'a pas
        # d'argument, *ARG est justement la case de l'adresse de retour
        code = """\t// return
\t// FRAME = LCL
\t@LCL
\tD=M
\t@R13
\tM=D
\t// RET = *(FRAME - 5)
\t@5
\tA=D-A
\tD=M
\t@R14
\tM=D
\t// *ARG = le résultat (sommet de la pile)
\t@SP
\tAM=M-1
\tD=M
\t@ARG
\tA=M
\tM=D
\t// SP = ARG + 1
\t@ARG
\tD=M+1
\t@SP
\tM=D
"""
        # ordre inverse de call : THAT est juste avant FRAME, puis THIS, ...
        for registre in ['THAT', 'THIS', 'ARG', 'LCL']:
            code += f"""\t// restaurer {registre}
\t@R13
\tAM=M-1
\tD=M
\t@{registre}
\tM=D
"""
        return code + """\t// goto RET
\t@R14
\tA=M
\t0;JMP
"""
