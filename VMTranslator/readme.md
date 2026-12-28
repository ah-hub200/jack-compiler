# VMTranslator : travail réalisé

Traducteur du langage VM vers l'assembleur Hack (TP2 et TP3). Le mode d'emploi est dans le
`.github/README.md`.

| Fichier | Travail réalisé |
|---|---|
| `Reader.py` | docstrings et commentaires |
| `Lexer.py`, `Parser.py` | docstrings ; noms avec `_`, `.` et `:` acceptés ; `function` et `call` en minuscules acceptés |
| `Generator.py` | docstrings ; donne à `branching.py` le nom de la fonction en cours |
| `pushpop.py` | `push` et `pop` pour tous les segments |
| `arith.py` | `add sub neg eq gt lt and or not` |
| `branching.py` | `label`, `goto`, `if-goto`, puis étiquettes uniques `f$X` |
| `function.py` | `function`, `call`, `return` |
| `Translator.py` | bootstrap avec `Sys.init`, option `--noinit` |

## Tests officiels

Les `.asm` ont été exécutés dans un petit simulateur Hack en Python, avec les valeurs des fichiers
`.tst` et `.cmp` du prof. Ils n'ont pas encore été lancés dans le simulateur officiel.

| Dossier | Test | Bootstrap | Résultat |
|---|---|---|---|
| `07/` | SimpleAdd, StackTest, BasicTest, PointerTest, StaticTest | `--noinit` | 5 réussis sur 5 |
| `08/` | BasicLoop, FibonacciSeries, SimpleFunction | `--noinit` | 3 réussis sur 3 |
| `08/` | NestedCall, FibonacciElement, StaticsTest | `Sys.init` | 3 réussis sur 3 |

Nos propres tests sont dans `test/etape2`, `test/etape3` et `test/etape4`. Ils passent aussi.

## Limites connues

- `lt` et `gt` se trompent si la différence des deux nombres dépasse 16 bits (`32767 gt -1`).
- Il faut un espace avant un commentaire : `add // texte`, pas `add//texte`.
- Avec tout l'OS Jack, l'assembleur dépasse la ROM Hack (32 768 instructions).
