# Jack to Hack compiler

This project translates programs written in **Jack**, a small language that looks like Java, into **assembly code** for the Hack computer. It is written in Python, with no external library.

Hi, I am **Ayoub**, a second-year Computer Science student at the University of Orléans. This is a university project, based on the [nand2tetris](https://www.nand2tetris.org) course. This page explains the project.

**What I am doing now:** running the tests in the official nand2tetris simulator, one by one.

## The project in short

A computer does not understand a language like Jack directly. The code must be translated, step by step, into simple instructions for the machine. This project contains the two translators that do this work.

## How it works

The translation has two steps, with one translator for each step:

```
Main.jack  ──[ Jack/ ]──>  Main.vm  ──[ VMTranslator/ ]──>  Main.asm
 Jack code                 VM code                          Hack assembly
```

Both translators have the same structure:

```
Reader  ──>  Lexer  ──>  Parser  ──>  Generator
characters   words       structure    translated code
```

### Example: from Jack to VM

`jackfile/Seven/Main.jack`:

```java
do Output.printInt(1 + (2 * 3));
```

becomes, in `Main.vm`:

```
push constant 1
push constant 2
push constant 3
call Math.multiply 2
add
call Output.printInt 1
pop temp 0
```

### Example: from VM to assembly

`add` takes the two values at the top of the stack and replaces them with their sum:

```
@SP
AM=M-1
D=M
A=A-1
M=D+M
```

## What this project is about

- how a stack works, and how a function call uses it
- how a compiler reads a program: characters, words, then a tree
- how objects, arrays and loops become simple machine instructions
- working with Git

## Folders

| Folder | Content |
|---|---|
| `Jack/` | compiler: Jack → VM |
| `VMTranslator/` | translator: VM → Hack assembly |
| `jackfile/` | 6 Jack programs: Seven, ConvertToBin, Square, Average, Pong, ComplexArrays |
| `07/`, `08/` | nand2tetris tests for the VM translator |

## How to use it

You need **Python 3.10 or newer**.

**Compile a Jack program:**

```bash
cd Jack
python3 Translator.py ../jackfile/Seven
```

The `.vm` files are written next to the `.jack` files. To run the program, open the [VM simulator](https://nand2tetris.github.io/web-ide/vm) and load the folder `jackfile/Seven`. It shows `7`.

**Translate a VM program into assembly:**

```bash
cd VMTranslator
python3 Translator.py ../08/NestedCall ../08/NestedCall/NestedCall.asm
python3 Translator.py --noinit ../07/SimpleAdd/SimpleAdd.vm ../07/SimpleAdd/SimpleAdd.asm
```

Use `--noinit` for small tests that have no `Sys.init` function. To run a test, open the [CPU simulator](https://nand2tetris.github.io/web-ide/cpu), load the `.asm` file in the ROM and the `.tst` file in the test panel, then compare with the `.cmp` file.

## Tests

| Tests | Result |
|---|---|
| 11 nand2tetris tests (`07/`, `08/`) | pass |
| 6 Jack programs (`jackfile/`) | pass |

These results come from small Hack and VM simulators written in Python, which are not in this repository. Not all the tests have been run in the official simulator yet.

## Known limits

- `lt` and `gt` give a wrong answer when the difference between the two numbers does not fit in 16 bits (example: `32767 gt -1`).
- In a `.vm` file, a comment needs a space before it: `add // text`, not `add//text`.
- With the complete Jack OS, the assembly code is too big for the Hack ROM (32,768 instructions). Jack programs therefore run in the VM simulator, not as `.asm`.

## Credits

- Based on a university group project. `label`, `goto` and `if-goto` were translated by a classmate.
- **Starting code** and exercises: given by my teacher.
- **Hack computer, Jack language, tests and example programs:** nand2tetris, by Noam Nisan and Shimon Schocken.
