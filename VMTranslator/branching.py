"""Traduction des commandes de branchement : label, goto et if-goto.

Tous les fichiers .vm d'un dossier vont dans un seul .asm. Deux fonctions
peuvent avoir la même étiquette VM, mais une étiquette assembleur doit être
unique. On ajoute donc un préfixe : « label X » dans f devient (f$X).
"""

class Branching:
    """Traduit les commandes de branchement en assembleur Hack.

    Attributs :
        prefixe -- nom de la fonction en cours de traduction, ou nom du
                   fichier .vm si on n'est pas dans une fonction
    """

    def __init__(self, nomClass):
        """Au début du fichier, on n'est dans aucune fonction."""
        self.prefixe = nomClass

    def entrerFonction(self, nom):
        """Retient le nom de la fonction en cours.

        Le Generator appelle cette méthode à chaque commande Function.
        """
        self.prefixe = nom

    def etiquette(self, label):
        """Retourne l'étiquette assembleur unique : BOUCLE -> f$BOUCLE."""
        return self.prefixe + "$" + label

    def asm(self, command):
        """Retourne l'assembleur de la commande, selon son type."""
        type = command['type']      #asm est la méthode que Generator appelle.

        match type:
            case 'label':
                return self._commandlabel(command)
            case 'goto':
                return self._commandgoto(command)
            case 'if-goto':
                return self._commandifgoto(command)
            case _:
                print(f'SyntaxError : {command}')
                exit()    # On a une condition d'appel de commande selon le type c'est à dire
                        # si le type est label on appelle _commandlabel et dans tous les autres
                        # cas  : une erreur, un message est affiché et on arrête le programme

    def _commandlabel(self, command):
        """Traduit « label X » en la déclaration d'étiquette (f$X)."""
        label = command['label']
        return f"""\t// label {label}
({self.etiquette(label)})
"""

    def _commandgoto(self, command):
        """Traduit « goto X » : saute toujours à l'étiquette X."""
        label = command['label']

        return f"""\t// goto {label}
\t@{self.etiquette(label)}
\t0;JMP
"""

    def _commandifgoto(self, command):
        """Dépile la valeur du sommet de la pile et saute à X si elle n'est pas nulle."""
        label = command['label']

        return f"""\t// if-goto {label}
\t@SP
\tAM=M-1
\tD=M
\t@{self.etiquette(label)}
\tD;JNE
"""
