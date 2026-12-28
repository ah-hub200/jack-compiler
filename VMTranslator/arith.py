"""Traduction des commandes arithmétiques et logiques.

Commandes : add, sub, neg, eq, gt, lt, and, or, not.
Les opérandes sont en haut de la pile. Le résultat les remplace.
Pour les comparaisons, vrai vaut -1 et faux vaut 0.
"""

class Arithmetic:
    """Traduit les commandes arithmétiques et logiques en assembleur Hack.

    Attributs :
        cpt      -- compteur, pour fabriquer des étiquettes uniques
        nomClass -- nom du fichier .vm sans l'extension
    """

    def __init__(self, nomClass):
        """Garde le nom du fichier et met le compteur à 0."""
        self.cpt = 0
        self.nomClass = nomClass

    def nextEtiquette(self):
        """Retourne une nouvelle étiquette unique : nomClass$1, nomClass$2, ..."""
        self.cpt += 1
        return self.nomClass + "$" + str(self.cpt)

    def asm(self,command):
        """Retourne l'assembleur de la commande.

        Le Generator appelle cette méthode. Les commandes qui se ressemblent
        partagent la même traduction.
        """
        type = command['type']

        match type:
            case 'add'|'sub'|'or'|'and': return self._commandadd(command)
            case 'neg'|'not': return self._commandneg(command)
            case 'eq'|'neq'|'lt'|'gt': return self._commandeq(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()

    def _commandadd(self,command):
        """Traduit les operations add, sub, and, or"""
        operations = {'add': 'M=D+M', 'sub': 'M=M-D', 'and': 'M=D&M', 'or': 'M=D|M'}
        op = operations[command['type']]
        return f"""\t// {command['type']}
\t@SP
\tAM=M-1
\tD=M
\tA=A-1
\t{op}
"""

    def _commandneg(self,command):
        """Traduit les operations neg, not"""
        operations = {'neg': 'M=-M', 'not': 'M=!M'}
        op = operations[command['type']]
        # une valeur lue, un résultat écrit au même endroit : SP ne change pas
        return f"""\t// {command['type']}
\t@SP
\tA=M-1
\t{op}
"""

    def _commandeq(self,command):
        """Traduit les operations eq, neq, lt, gt"""
        sauts = {'eq': 'JEQ', 'neq': 'JNE', 'lt': 'JLT', 'gt': 'JGT'}
        saut = sauts[command['type']]
        etiquette = self.nextEtiquette()
        # D = x - y, puis on compare D à 0. Le résultat remplace x.
        return f"""\t// {command['type']}
\t@SP
\tAM=M-1
\tD=M
\tA=A-1
\tD=M-D
\t@{etiquette}
\tD;{saut}
\t@SP
\tA=M-1
\tM=0
\t@{etiquette}.end
\t0;JMP
({etiquette})
\t@SP
\tA=M-1
\tM=-1
({etiquette}.end)
"""
