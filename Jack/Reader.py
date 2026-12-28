"""Lecture d'un fichier caractère par caractère.

C'est la première étape du compilateur : Reader -> Lexer -> Parser -> Generator.
Le Reader donne un caractère à la fois, avec sa position (ligne, colonne).
La position sert à écrire des messages d'erreur précis.

Utilisation : python3 Reader.py Main.jack
"""

import os
import sys


class Reader:
    """Lit un fichier texte, un caractère à la fois.

    Attributs :
        file  -- le fichier ouvert
        char  -- le caractère courant, pas encore consommé ('' à la fin du fichier,
                 None si le fichier n'existe pas)
        _line -- la ligne du caractère courant (commence à 1)
        _col  -- la colonne du caractère courant (commence à 1)
    """

    def __init__(self, file):
        """Ouvre le fichier et lit le premier caractère."""
        self.char = None
        self._line = 1
        self._col = 1
        if os.path.exists(file):
            self.file = open(file, "r")
            self.char = self.file.read(1)

    def look(self):
        """Retourne le caractère courant sans avancer, ou None à la fin du fichier.

        Le résultat est un dictionnaire : {'line': ..., 'col': ..., 'char': ...}.
        """
        if self.char:
            return {'line': self._line, 'col': self._col, 'char': self.char}
        return None

    def next(self):
        """Retourne le caractère courant (ou None à la fin), puis avance d'un caractère."""
        if self.char:
            res = {'line': self._line, 'col': self._col, 'char': self.char}
            if self.hasNext():
                if self.char == '\n':
                    self._line += 1
                    self._col = 1
                else:
                    self._col += 1
                self.char = self.file.read(1)
                if not self.hasNext():
                    self.file.close()
            else :
                self.char = None
            return res
        else :
            return None

    def hasNext(self):
        """Retourne True s'il reste au moins un caractère à lire."""
        if self.char:
            return True
        else:
            return False

    def __iter__(self):
        """Permet d'écrire : for c in lecteur."""
        return self

    def __next__(self):
        """Donne le caractère suivant à la boucle for, ou arrête la boucle."""
        if self.hasNext():
            return self.next()
        else:
            raise StopIteration


if __name__ == "__main__":
    file = sys.argv[1]
    print('-----debut')
    lecteur = Reader(file)
    for c in lecteur:
        print(c)
    print('-----fin')
