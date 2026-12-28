// Bootstrap
    @256
    D=A
    @SP
    M=D
	// call Sys.init 0
	// empiler l'adresse de retour
	@Bootstrap$ret.1
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler LCL
	@LCL
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler ARG
	@ARG
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THIS
	@THIS
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THAT
	@THAT
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// ARG = SP - 5 - 0
	@SP
	D=M
	@5
	D=D-A
	@ARG
	M=D
	// LCL = SP
	@SP
	D=M
	@LCL
	M=D
	// goto Sys.init
	@Sys.init
	0;JMP
(Bootstrap$ret.1)


//code de test/etape4/appels/Sys.vm
	// function Sys.init 0
(Sys.init)
	// push constant 4000
	@4000
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop pointer 0
	@SP
	AM=M-1
	D=M
	@3
	M=D
	// push constant 5000
	@5000
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop pointer 1
	@SP
	AM=M-1
	D=M
	@4
	M=D
	// push constant 40
	@40
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// call Sys.ajoute2 1
	// empiler l'adresse de retour
	@Sys$ret.1
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler LCL
	@LCL
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler ARG
	@ARG
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THIS
	@THIS
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THAT
	@THAT
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// ARG = SP - 5 - 1
	@SP
	D=M
	@6
	D=D-A
	@ARG
	M=D
	// LCL = SP
	@SP
	D=M
	@LCL
	M=D
	// goto Sys.ajoute2
	@Sys.ajoute2
	0;JMP
(Sys$ret.1)
	// pop temp 0
	@SP
	AM=M-1
	D=M
	@5
	M=D
	// call Sys.sept 0
	// empiler l'adresse de retour
	@Sys$ret.2
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler LCL
	@LCL
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler ARG
	@ARG
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THIS
	@THIS
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THAT
	@THAT
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// ARG = SP - 5 - 0
	@SP
	D=M
	@5
	D=D-A
	@ARG
	M=D
	// LCL = SP
	@SP
	D=M
	@LCL
	M=D
	// goto Sys.sept
	@Sys.sept
	0;JMP
(Sys$ret.2)
	// pop temp 1
	@SP
	AM=M-1
	D=M
	@6
	M=D
	// label FIN
(Sys.init$FIN)
	// goto FIN
	@Sys.init$FIN
	0;JMP
	// function Sys.ajoute2 3
(Sys.ajoute2)
	// local 0 = 0
	@SP
	A=M
	M=0
	@SP
	M=M+1
	// local 1 = 0
	@SP
	A=M
	M=0
	@SP
	M=M+1
	// local 2 = 0
	@SP
	A=M
	M=0
	@SP
	M=M+1
	// push constant 1
	@1
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop pointer 0
	@SP
	AM=M-1
	D=M
	@3
	M=D
	// push constant 2
	@2
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop pointer 1
	@SP
	AM=M-1
	D=M
	@4
	M=D
	// push argument 0
	@0
	D=A
	@ARG
	A=D+M
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop local 1
	@1
	D=A
	@LCL
	D=D+M
	@R13
	M=D
	@SP
	AM=M-1
	D=M
	@R13
	A=M
	M=D
	// push local 0
	@0
	D=A
	@LCL
	A=D+M
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push local 1
	@1
	D=A
	@LCL
	A=D+M
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push local 2
	@2
	D=A
	@LCL
	A=D+M
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// add
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D+M
	// add
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D+M
	// call Sys.plus1 1
	// empiler l'adresse de retour
	@Sys$ret.3
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler LCL
	@LCL
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler ARG
	@ARG
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THIS
	@THIS
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THAT
	@THAT
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// ARG = SP - 5 - 1
	@SP
	D=M
	@6
	D=D-A
	@ARG
	M=D
	// LCL = SP
	@SP
	D=M
	@LCL
	M=D
	// goto Sys.plus1
	@Sys.plus1
	0;JMP
(Sys$ret.3)
	// call Sys.plus1 1
	// empiler l'adresse de retour
	@Sys$ret.4
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler LCL
	@LCL
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler ARG
	@ARG
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THIS
	@THIS
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// empiler THAT
	@THAT
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// ARG = SP - 5 - 1
	@SP
	D=M
	@6
	D=D-A
	@ARG
	M=D
	// LCL = SP
	@SP
	D=M
	@LCL
	M=D
	// goto Sys.plus1
	@Sys.plus1
	0;JMP
(Sys$ret.4)
	// return
	// FRAME = LCL
	@LCL
	D=M
	@R13
	M=D
	// RET = *(FRAME - 5)
	@5
	A=D-A
	D=M
	@R14
	M=D
	// *ARG = le résultat (sommet de la pile)
	@SP
	AM=M-1
	D=M
	@ARG
	A=M
	M=D
	// SP = ARG + 1
	@ARG
	D=M+1
	@SP
	M=D
	// restaurer THAT
	@R13
	AM=M-1
	D=M
	@THAT
	M=D
	// restaurer THIS
	@R13
	AM=M-1
	D=M
	@THIS
	M=D
	// restaurer ARG
	@R13
	AM=M-1
	D=M
	@ARG
	M=D
	// restaurer LCL
	@R13
	AM=M-1
	D=M
	@LCL
	M=D
	// goto RET
	@R14
	A=M
	0;JMP
	// function Sys.plus1 0
(Sys.plus1)
	// push argument 0
	@0
	D=A
	@ARG
	A=D+M
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 1
	@1
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// add
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D+M
	// return
	// FRAME = LCL
	@LCL
	D=M
	@R13
	M=D
	// RET = *(FRAME - 5)
	@5
	A=D-A
	D=M
	@R14
	M=D
	// *ARG = le résultat (sommet de la pile)
	@SP
	AM=M-1
	D=M
	@ARG
	A=M
	M=D
	// SP = ARG + 1
	@ARG
	D=M+1
	@SP
	M=D
	// restaurer THAT
	@R13
	AM=M-1
	D=M
	@THAT
	M=D
	// restaurer THIS
	@R13
	AM=M-1
	D=M
	@THIS
	M=D
	// restaurer ARG
	@R13
	AM=M-1
	D=M
	@ARG
	M=D
	// restaurer LCL
	@R13
	AM=M-1
	D=M
	@LCL
	M=D
	// goto RET
	@R14
	A=M
	0;JMP
	// function Sys.sept 0
(Sys.sept)
	// push constant 7
	@7
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// return
	// FRAME = LCL
	@LCL
	D=M
	@R13
	M=D
	// RET = *(FRAME - 5)
	@5
	A=D-A
	D=M
	@R14
	M=D
	// *ARG = le résultat (sommet de la pile)
	@SP
	AM=M-1
	D=M
	@ARG
	A=M
	M=D
	// SP = ARG + 1
	@ARG
	D=M+1
	@SP
	M=D
	// restaurer THAT
	@R13
	AM=M-1
	D=M
	@THAT
	M=D
	// restaurer THIS
	@R13
	AM=M-1
	D=M
	@THIS
	M=D
	// restaurer ARG
	@R13
	AM=M-1
	D=M
	@ARG
	M=D
	// restaurer LCL
	@R13
	AM=M-1
	D=M
	@LCL
	M=D
	// goto RET
	@R14
	A=M
	0;JMP
