"""Traduction des commandes push et pop.

push segment i : copie la valeur de segment[i] en haut de la pile.
pop segment i  : enlève le haut de la pile et le range dans segment[i].

SP contient l'adresse de la première case libre, juste après le sommet.
Donc push écrit à l'adresse SP puis augmente SP ; pop diminue SP puis lit.
"""

class Pushpop:
    """Traduit les commandes push et pop en assembleur Hack.

    Attributs :
        nomClass  -- nom du fichier .vm sans l'extension (pour le segment static)
        dicolocal -- registre Hack qui contient l'adresse de base du segment
        dicofixe  -- adresse de base des segments qui ont une place fixe
    """

    def __init__(self, nomClass):
        """Garde le nom du fichier et prépare la table des segments."""
        self.nomClass = nomClass
        self.dicolocal = {'local':'LCL','argument':'ARG','this':'THIS','that':'THAT'}
        self.dicofixe = {'pointer':3,'temp':5}

    def asm(self,command):
        """Retourne l'assembleur de la commande, selon son type : push ou pop."""
        type = command['type']
        match type:
            case 'push': return self._commandpush(command)
            case 'pop' : return self._commandpop(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()

    def _commandpush(self, command):
        """Choisit la traduction de push selon le segment."""
        segment = command['segment']
        # segment=local|argument|static|constant|this|that|pointer
        match segment:
            # Faire une fonction par type de segment
            case 'constant':
                return self._commandpushconstant(command)
            case 'local' | 'argument' | 'this' | 'that':
                return self._commandpushlatt(command)
            case 'static':
                return self._commandpushstatic(command)
            case 'temp'|'pointer':
                return self._commandpushtemp(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()

    def _commandpushlatt(self, command):
        """Traduit push pour local, argument, this et that.

        Le registre donne l'adresse de base. La valeur est à l'adresse base + i.
        """
        i = command['parameter']
        base = self.dicolocal[command['segment']]
        # A = base + i, puis D = la valeur lue, puis on empile D
        return f"""\t// push {command['segment']} {i}
\t@{i}
\tD=A
\t@{base}
\tA=D+M
\tD=M
\t@SP
\tA=M
\tM=D
\t@SP
\tM=M+1
"""

    def _commandpushconstant(self, command):
        """Traduit « push constant i » : empile le nombre i."""
        i = command['parameter']
        # @i met le nombre i dans A : ici A est la valeur, pas une adresse
        return f"""\t// push constant {i}
\t@{i}
\tD=A
\t@SP
\tA=M
\tM=D
\t@SP
\tM=M+1
"""

    def _commandpushstatic(self, command):
        """Traduit « push static i » : empile la variable nomClass.i."""
        i = command['parameter']
        # l'assembleur choisit lui-même l'adresse du symbole (à partir de 16)
        return f"""\t// push static {i}
\t@{self.nomClass}.{i}
\tD=M
\t@SP
\tA=M
\tM=D
\t@SP
\tM=M+1
"""

    def _commandpushtemp(self, command):
        """Traduit push pour temp et pointer.

        L'adresse est fixe : 5 + i pour temp, 3 + i pour pointer.
        """
        i = command['parameter']
        adresse = self.dicofixe[command['segment']] + int(i)
        return f"""\t// push {command['segment']} {i}
\t@{adresse}
\tD=M
\t@SP
\tA=M
\tM=D
\t@SP
\tM=M+1
"""

    def _commandpop(self, command):
        """Choisit la traduction de pop selon le segment.

        « pop constant i » n'existe pas : une constante n'est pas une case mémoire.
        """
        segment = command['segment']
        # segment=local|argument|static|constant|this|that|pointer
        match segment:
            # Faire une fonction par type de segment
            case 'local' | 'argument' | 'this' | 'that':
                return self._commandpoplatt(command)
            case 'static':
                return self._commandpopstatic(command)
            case 'temp'|'pointer':
                return self._commandpoptemp(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()

    def _commandpoplatt(self, command):
        """Traduit pop pour local, argument, this et that.

        L'adresse base + i est gardée dans R13, car D doit ensuite servir
        à transporter la valeur dépilée.
        """
        i = command['parameter']
        base = self.dicolocal[command['segment']]
        return f"""\t// pop {command['segment']} {i}
\t@{i}
\tD=A
\t@{base}
\tD=D+M
\t@R13
\tM=D
\t@SP
\tAM=M-1
\tD=M
\t@R13
\tA=M
\tM=D
"""

    def _commandpopstatic(self, command):
        """Traduit « pop static i » : dépile dans la variable nomClass.i."""
        i = command['parameter']
        return f"""\t// pop static {i}
\t@SP
\tAM=M-1
\tD=M
\t@{self.nomClass}.{i}
\tM=D
"""

    def _commandpoptemp(self, command):
        """Traduit pop pour temp et pointer (même adresse fixe que push)."""
        i = command['parameter']
        adresse = self.dicofixe[command['segment']] + int(i)
        return f"""\t// pop {command['segment']} {i}
\t@SP
\tAM=M-1
\tD=M
\t@{adresse}
\tM=D
"""
