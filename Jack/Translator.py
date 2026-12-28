"""Programme principal : traduit un fichier .jack, ou un dossier, en code VM.

Chaque classe donne un fichier .vm, écrit à côté du fichier .jack.

Utilisation : python3 Translator.py <fichier.jack | dossier>
"""
import os
import glob
import sys
import Generator


class Translator:
    """Applique le Generator à un ou plusieurs fichiers.

    Attributs :
        files -- le chemin du fichier .jack ou du dossier
    """

    def __init__(self, files):
        """Garde le chemin à traduire."""
        self.files = files

    def translate(self):
        """Traduit le fichier, ou tous les fichiers .jack du dossier."""

        if os.path.isfile(self.files):
            self._translateonefile(self.files)
        else:
            if os.path.isdir(self.files):
                for file in glob.glob(f'{self.files}/*.jack'):
                    self._translateonefile(file)

    def _translateonefile(self, file):
        """Traduit un seul fichier .jack."""
        generator = Generator.Generator(file)
        generator.jackclass()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: Translator.py <jack file| dir>")
    else:
        jackfiles = sys.argv[1]
        translator = Translator(jackfiles)
        translator.translate()
