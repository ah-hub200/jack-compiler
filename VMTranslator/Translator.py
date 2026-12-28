"""Programme principal : traduit un fichier .vm, ou un dossier, en un seul .asm.

Utilisation : python3 Translator.py [--noinit] <fichier.vm | dossier> <fichier.asm>

--noinit : le bootstrap prépare la pile, mais n'appelle pas la fonction de
départ. À utiliser pour les petits tests qui n'ont pas de Sys.init.
"""

import os
import glob
import sys

import Generator
import function

class Translator:
    """Écrit le programme assembleur complet.

    Attributs :
        asm      -- le fichier .asm ouvert en écriture
        files    -- le chemin du fichier .vm ou du dossier
        function -- sert à générer l'appel de la fonction de départ
        init     -- False si on ne veut pas appeler la fonction de départ
    """

    def __init__(self, files, asm, init=True):
        """Ouvre le fichier .asm (son ancien contenu est effacé)."""
        self.asm = open(asm, "w")
        self.files = files
        self.init = init
        # nom spécial : avec "Sys", les étiquettes pourraient être les mêmes que
        # celles du fichier Sys.vm
        self.function = function.Function("Bootstrap")

    def translate(self):
        """Écrit le bootstrap, puis le code de chaque fichier .vm.

        Si files est un dossier, tous ses fichiers .vm vont dans le même .asm.
        """
        self.asm.write(self._bootstrap())
        if os.path.isfile(self.files):
            self._translateonefile(self.files)
        else:
            if os.path.isdir(self.files):
                for file in glob.glob(f'{self.files}/*.vm'):
                    self._translateonefile(file)

    def _translateonefile(self, file):
        """Traduit un seul fichier .vm et ajoute son code dans le .asm."""
        self.asm.write(f"""\n//code de {file}\n""")
        generator = Generator.Generator(file)
        for command in generator:
            self.asm.write(command)

    def _bootstrap(self):
        """Retourne le code de démarrage du programme.

        Il place le début de la pile à l'adresse 256 (SP = 256), puis il appelle
        Sys.init (sauf avec l'option --noinit).
        """
        init = ''
        if self.init:
            init = self.function._commandcall({'type': 'Call', 'function': 'Sys.init', 'parameter': '0'})

        return f"""// Bootstrap
    @256
    D=A
    @SP
    M=D
{init}
"""


if __name__ == "__main__":
    # on sépare l'option des deux chemins, pour l'accepter à n'importe quelle place
    args = [a for a in sys.argv[1:] if a != '--noinit']
    if len(args) != 2:
        print("Usage: Translator.py [--noinit] <vm file| dir> <asm file>")
    else:
        vmfiles=args[0]
        asmfile=args[1]
        translator = Translator(vmfiles, asmfile, '--noinit' not in sys.argv)
        translator.translate()
