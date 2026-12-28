"""Analyse lexicale : découpe un programme Jack en mots (tokens).

Types de tokens : symbol, keyword, identifier, StringConstant, IntegerConstant.
Les espaces et les commentaires sont ignorés.

Utilisation : python3 Lexer.py Main.jack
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
        tokens -- le token courant et le suivant, lus en avance (None à la fin)
    """

    def __init__(self, file):
        """Crée le Reader et lit les deux premiers tokens en avance."""
        self.reader = Reader.Reader(file)
        self.tokens = [self._read(),self._read()]

    def _comment(self):
        """Saute un commentaire et retourne None.

        Si le / n'est pas le début d'un commentaire, c'est une division : la
        méthode retourne '/'.
        """
        self.reader.next()
        t = self.reader.look()
        if t is None:
            return '/'
        if t['char'] == '/':
            while self.reader.hasNext() and self.reader.look()['char'] != '\n':
                self.reader.next()
            return None
        if t['char'] == '*':
            self.reader.next()
            previous = ''
            while self.reader.hasNext():
                char = self.reader.next()['char']
                if previous == '*' and char == '/':
                    return None
                previous = char
            raise SyntaxError(f'Unterminated comment at line {self.line}, column {self.col}')
        return '/'

    def _skip(self):
        """Avance d'un caractère."""
        self.reader.next()
        return

    def _toke(self):
        """Lit un mot entier : lettres, chiffres et _."""
        res = ''
        t = self.reader.look()
        while t is not None and re.fullmatch(r'[a-zA-Z0-9_]', t['char']):
            t = self.reader.next()
            res += t['char']
            t = self.reader.look()
        return res

    def _stringConstant(self):
        """Lit une chaîne entre guillemets. Les guillemets sont gardés."""
        res = '"'
        t = self.reader.next()
        if self.reader.hasNext():
            t = self.reader.next()
        else:
            return '""'
        while t is not None and t['char'] != '\"':
            res += t['char']
            t = self.reader.next()
        return res + '"'

    def next(self):
        """Retourne le token courant, puis avance d'un token."""
        res = self.tokens[0]
        self.tokens[0]=self.tokens[1]
        self.tokens[1] = self._read()
        return res

    def _read(self):
        """Lit le prochain token du fichier, ou retourne None à la fin.

        Si un caractère ou un mot est inconnu, affiche une erreur et arrête.
        """
        token = None
        while self.reader.hasNext() and token is None:
            self.line = self.reader._line
            self.col = self.reader._col
            t = self.reader.look()
            char = t['char']
            match char:
                case '/':
                    if self._comment() is not None:
                        token = "/"
                case '(' | ')' | '[' | ']' | '{' | '}' | ',' | ';' | '=' | '.' | '+' | '-' | '*' | '&' | '|' | '~' | '<' | '>':
                    token = char
                    self._skip()
                case ' ' | '\t' | '\n':
                    self._skip()
                case char if re.fullmatch(r'[a-zA-Z0-9_]', char):
                    token = self._toke()
                case '"':
                    token = self._stringConstant()
                case _:
                    print(f'SyntaxError : line={self.line}, col={self.col}')
                    exit()

        if token is None:
            return None
        else:
            pattern = self._pattern()
            group = pattern.fullmatch(token)
            if group is None:
                print(f'SyntaxError (line={self.line}, col={self.col}): {token}')
                exit()
            else:
                return {'line': self.line, 'col': self.col, 'type': group.lastgroup, 'token': token}

    def hasNext(self):
        """Retourne True s'il reste au moins un token."""
        return self.tokens[0] is not None

    def hasNext2(self):
        """Retourne True s'il reste au moins deux tokens."""
        return self.tokens[1] is not None

    def look(self):
        """Retourne le token courant sans avancer."""
        return self.tokens[0]

    def look2(self):
        """Retourne le token qui suit le token courant, sans avancer."""
        return self.tokens[1]

    def _pattern(self):
        """Retourne l'expression régulière qui donne le type d'un mot.

        Les mots du langage (keyword) sont testés avant les noms (identifier).
        """
        return re.compile(r"""
            (?P<symbol>[()[\]{},;=.+\-*/&|~<>])|
            (?P<keyword>class|constructor|method|function|int|boolean|char|void|var|static|field|let|do|if|else|while|return|true|false|null|this) |
            (?P<identifier>[a-zA-Z_][a-zA-Z0-9_]*) | # identifiant
            (?P<StringConstant>\"[^\n]*\") | # chaine de caracteres sans retour a la ligne
            (?P<IntegerConstant>[0-9]+) | # des entiers  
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
