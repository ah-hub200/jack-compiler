"""Lecture d'un fichier caractère par caractère.

C'est la première étape du traducteur : Reader -> Lexer -> Parser -> Generator.
Le Reader donne un caractère à la fois, avec sa position (ligne, colonne).
La position sert à écrire des messages d'erreur précis.

Utilisation : python3 Reader.py fichier.vm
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
        # None = rien à lire (utile si le fichier n'existe pas)
        self.char = None
        self._line = 1
        self._col = 1
        if os.path.exists(file):
            self.file = open(file, "r")
            self.char = self.file.read(1)

    def look(self):
        """Retourne le caractère courant sans avancer.

        Le résultat est un dictionnaire : {'line': ..., 'col': ..., 'char': ...}.
        """
        return {'line': self._line, 'col': self._col, 'char': self.char}

    def next(self):
        """Retourne le caractère courant, puis avance d'un caractère.

        Même forme de résultat que look(). À la fin du fichier, 'char' vaut ''.
        """
        res = {'line': self._line, 'col': self._col, 'char': self.char}
        if self.hasNext():
            # après une fin de ligne, on recommence à la colonne 1
            if self.char == '\n':
                self._line += 1
                self._col = 1
            else:
                self._col += 1
            self.char = self.file.read(1)
            # tout est lu : on ferme le fichier
            if not self.hasNext():
                self.file.close()
        return res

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
