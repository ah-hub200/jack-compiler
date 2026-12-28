"""Analyse lexicale : découpe le fichier .vm en mots (tokens).

Le Lexer utilise le Reader. Il regroupe les caractères en mots, donne un type
à chaque mot, et ignore les espaces et les commentaires.

Exemple : « push constant 7 » donne trois tokens, de types
pushpop, segment et int.

Utilisation : python3 Lexer.py fichier.vm
"""

import re
import sys

import Reader


class Lexer:
    """Donne les tokens du fichier, un par un.

    Un token est un dictionnaire :
    {'line': ..., 'col': ..., 'type': ..., 'token': le mot lu}.

    Attributs :
        reader -- le Reader qui donne les caractères
        token  -- le token courant, lu en avance (None à la fin du fichier)
    """

    def __init__(self, file):
        """Crée le Reader et lit le premier token en avance."""
        self.reader = Reader.Reader(file)
        self.token = self._read()

    def _comment(self):
        """Saute un commentaire.

        Deux formes : // jusqu'à la fin de la ligne, ou /* jusqu'à */.
        """
        t = self.reader.next()
        if self.reader.hasNext():
            t = self.reader.next()
        else:
            return
        # le deuxième caractère donne la forme : // ou /*
        if t['char'] == '/':
            # hasNext : le fichier peut finir par un commentaire sans retour à la ligne
            while self.reader.hasNext() and t['char'] != '\n':
                t = self.reader.next()
            return
        else:
            while True:
                # on cherche une étoile, puis on regarde si un / la suit
                while t is not None and t['char'] != '*':
                    t = self.reader.next()
                t = self.reader.next()
                if t is None or t['char'] == '/':
                    return

    def _skip(self):
        """Saute un caractère inutile (espace, tabulation, fin de ligne)."""
        self.reader.next()
        return

    def _toke(self):
        """Lit un mot entier et le retourne.

        Un mot contient des lettres, des chiffres, des tirets (pour if-goto) et
        les signes _ . : (pour les noms comme LOOP_START ou Sys.init).
        Le caractère qui suit le mot est consommé aussi.
        """
        res = ''
        t = self.reader.next()
        while t is not None and re.fullmatch(r'[a-zA-Z0-9_.:\-]', t['char']):
            res += t['char']
            t = self.reader.next()
        return res

    def next(self):
        """Retourne le token courant, puis lit le suivant."""
        res = self.token
        self.token = self._read()
        return res

    def _read(self):
        """Lit le prochain token du fichier.

        Retourne None à la fin du fichier. Si un caractère ou un mot est inconnu,
        affiche une erreur avec la position et arrête le programme.
        """
        token = None
        while self.reader.hasNext() and token is None:
            self.line = self.reader._line
            self.col = self.reader._col
            t = self.reader.look()
            char = t['char']
            # le premier caractère indique ce qu'il faut faire
            match char:
                case '/':
                    self._comment()
                case ' ' | '\t' | '\n':
                    self._skip()
                case char if re.fullmatch(r'[a-zA-Z0-9_.:]', char):
                    token = self._toke()
                case _:
                    print(f'SyntaxError : line={self.line}, col={self.col}')
                    exit()

        if token is None:
            return None
        else:
            # lastgroup est le nom du groupe reconnu : c'est le type du token
            pattern = self._pattern()
            group = pattern.fullmatch(token)
            if group is None:
                print(f'SyntaxError (line={self.line}, col={self.col}): {token}')
                exit()
            else:
                return {'line': self.line, 'col': self.col, 'type': group.lastgroup, 'token': token}

    def hasNext(self):
        """Retourne True s'il reste au moins un token."""
        return self.token is not None

    def look(self):
        """Retourne le token courant sans avancer."""
        return self.token

    def _pattern(self):
        """Retourne l'expression régulière qui donne le type d'un mot.

        Chaque groupe (?P<nom>...) est un type de token. L'ordre est important :
        les mots du langage VM sont testés avant le groupe string.
        """
        return re.compile(r"""
            (?P<pushpop>push|pop) |
            (?P<segment>local|argument|static|constant|this|that|pointer|temp) |
            (?P<branching>label|goto|if-goto) |
            (?P<arithmetic>add|sub|neg|eq|gt|lt|and|or|not) |
            (?P<function>Function|Call|function|call) |
            (?P<return>return) |
            (?P<string>[a-zA-Z_.:][a-zA-Z0-9_.:]*) | # label et nom de fonction
            (?P<int>[0-9]+) # des entiers 
        """, re.X)

    def __iter__(self):
        """Permet d'écrire : for token in lexer."""
        return self

    def __next__(self):
        """Donne le token suivant à la boucle for, ou arrête la boucle."""
        if self.hasNext():
            return self.next()
        else:
            raise StopIteration


if __name__ == "__main__":
    file = sys.argv[1]
    print('-----debut')
    lexer = Lexer(file)
    for token in lexer:
        print(token)
    print('-----fin')
