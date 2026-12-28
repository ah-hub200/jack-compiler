"""Génération de code : envoie chaque commande VM au bon module.

Modules : arith (calculs), pushpop (pile), branching (sauts),
function (fonctions).

Utilisation : python3 Generator.py fichier.vm (affiche l'assembleur)
"""

import sys
import Parser
import pushpop
import arith
import branching
import function
class Generator:
    """Donne le code assembleur d'un fichier .vm, commande par commande.

    Attributs :
        parser -- le Parser qui donne les commandes
        pushpop, arith, branching, function -- les quatre traducteurs
    """

    def __init__(self, file=None):
        """Crée le Parser et les quatre traducteurs pour ce fichier."""
        if file is not None:
            # test/Main.vm -> Main (on enlève le dossier et « .vm »)
            nomClass = file.split('/')[-1][0:-3]
            self.pushpop = pushpop.Pushpop(nomClass)
            self.arith = arith.Arithmetic(nomClass)
            self.branching= branching.Branching(nomClass)
            self.function = function.Function(nomClass)
            self.parser = Parser.Parser(file)
        else:
            print('No file given .vm')

    def __iter__(self):
        """Permet d'écrire : for code in generator."""
        return self

    def __next__(self):
        """Donne le code de la commande suivante, ou arrête la boucle for."""
        if self.parser is not None and self.parser.hasNext():
            return self._next()
        else:
            raise StopIteration

    def _next(self):
        """Lit une commande et retourne son code assembleur."""
        command = self.parser.next()
        if command is None:
            return None
        else:
            type = command['type']
            # type = push|pop|
            #        add|sub|neg|eq|gt|lt|and|or|not) |
            #        label|goto|if-goto|
            #        Function|Call|return

            match type:
                # Faire une fonction par type de commande
                case 'add' | 'sub' | 'neg' | 'eq' | 'gt' | 'lt' | 'and' | 'or' | 'not':
                    return self.arith.asm(command)
                case 'push'|'pop':
                    return self.pushpop.asm(command)
                case 'label'|'goto'|'if-goto':
                    return self.branching.asm(command)
                case 'Function'|'Call'|'return':
                    # les étiquettes qui suivent appartiennent à cette fonction
                    if type == 'Function':
                        self.branching.entrerFonction(command['function'])
                    return self.function.asm(command)
                case _:
                    print(f'SyntaxError : {command}')
                    exit()

if __name__ == '__main__':
    file = sys.argv[1]
    print('-----debut')
    generator = Generator(file)
    for command in generator:
        print(command)
    print('-----fin')
