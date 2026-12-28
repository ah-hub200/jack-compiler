"""Analyse syntaxique : regroupe les tokens en commandes VM.

Le Parser utilise le Lexer. Il vérifie que chaque commande a la bonne forme,
puis il la donne sous forme de dictionnaire.

Exemple : « push constant 7 » donne
{'line': 1, 'col': 1, 'type': 'push', 'segment': 'constant', 'parameter': '7'}

Utilisation : python3 Parser.py fichier.vm
"""

import sys
import Lexer


class Parser:
    """Donne les commandes VM du fichier, une par une.

    Attributs :
        lexer   -- le Lexer qui donne les tokens
        command -- la commande courante, lue en avance (None à la fin)
    """

    def __init__(self, file):
        """Crée le Lexer et lit la première commande en avance."""
        self.lexer = Lexer.Lexer(file)
        self.command = self._read()

    def next(self):
        """Retourne la commande courante, puis lit la suivante."""
        res = self.command
        self.command = self._read()
        return res

    def look(self):
        """Retourne la commande courante sans avancer."""
        return self.command

    def hasNext(self):
        """Retourne True s'il reste au moins une commande."""
        return self.command is not None

    def __iter__(self):
        """Permet d'écrire : for command in parser."""
        return self

    def __next__(self):
        """Donne la commande suivante à la boucle for, ou arrête la boucle."""
        if self.hasNext():
            return self.next()
        else:
            raise StopIteration

    def _read(self):
        """Lit la prochaine commande, selon le type de son premier token.

        Retourne None à la fin du fichier. Si le premier token n'est pas un début
        de commande, affiche une erreur et arrête le programme.
        """
        command = self.lexer.look()
        if command is None:
            return None
        else:
            # le premier mot suffit pour connaître la forme de la commande
            type = command['type']
            match type:
                case 'pushpop':
                    return self._commandpushpop()
                case 'branching':
                    return self._commandbranching()
                case 'arithmetic':
                    return self._commandarithmetic()
                case 'function':
                    return self._commandfunction()
                case 'return':
                    return self._commandreturn()
                case _:
                    print(f'SyntaxError : {command}')
                    exit()

    def _commandarithmetic(self):
        """Lit une commande arithmétique ou logique : un seul mot, comme « add »."""
        command = self.lexer.next()
        return {'line': command['line'], 'col': command['col'], 'type': command['token']}

    def _commandpushpop(self):
        """Lit « push segment i » ou « pop segment i » : trois mots."""
        command = self.lexer.next()
        segment = self.lexer.next()
        parameter = self.lexer.next()
        # vérifie : un segment, puis un entier
        if segment is None or parameter is None or segment['type'] != 'segment' or parameter['type'] != 'int':
            print(f"SyntaxError (line={command['line']}, col={command['col']}): {command['token']}")
            exit()

        return {'line': command['line'], 'col': command['col'], 'type': command['token']
            , 'segment': segment['token'], 'parameter': parameter['token']}

    def _commandbranching(self):
        """Lit « label X », « goto X » ou « if-goto X » : deux mots."""
        command = self.lexer.next()
        label = self.lexer.next()
        # vérifie : un nom d'étiquette
        if label is None or label['type'] != 'string':
            print(f"SyntaxError (line={command['line']}, col={command['col']}): {command['token']}")
            exit()

        return {'line': command['line'], 'col': command['col'], 'type': command['token']
            , 'label': label['token']}

    def _commandfunction(self):
        """Lit « Function f k » ou « Call f n » : trois mots.

        k est le nombre de variables locales, n est le nombre d'arguments.
        Le type de la commande est toujours 'Function' ou 'Call', même si le
        fichier .vm écrit ces mots en minuscules.
        """
        command = self.lexer.next()
        name = self.lexer.next()
        parameter = self.lexer.next()
        # vérifie : un nom de fonction, puis un entier
        if name is None or parameter is None or name['type'] != 'string' or parameter['type'] != 'int':
            print(f"SyntaxError (line={command['line']}, col={command['col']}): {command['token']}")
            exit()

        return {'line': command['line'], 'col': command['col'], 'type': command['token'].capitalize()
            , 'function': name['token'], 'parameter': parameter['token']}

    def _commandreturn(self):
        """Lit « return » : un seul mot."""
        command = self.lexer.next()
        return {'line': command['line'], 'col': command['col'], 'type': command['token']}


if __name__ == "__main__":
    file = sys.argv[1]
    print('-----debut')
    parser = Parser(file)
    for command in parser:
        print(command)
    print('-----fin')
