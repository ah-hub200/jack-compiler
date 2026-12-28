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


//code de ../08/FibonacciElement/Main.vm
	// function Main.fibonacci 0
(Main.fibonacci)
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
	// push constant 2
	@2
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// lt
	@SP
	AM=M-1
	D=M
	A=A-1
	D=M-D
	@Main$1
	D;JLT
	@SP
	A=M-1
	M=0
	@Main$1.end
	0;JMP
(Main$1)
	@SP
	A=M-1
	M=-1
(Main$1.end)
	// if-goto N_LT_2
	@SP
	AM=M-1
	D=M
	@Main.fibonacci$N_LT_2
	D;JNE
	// goto N_GE_2
	@Main.fibonacci$N_GE_2
	0;JMP
	// label N_LT_2
(Main.fibonacci$N_LT_2)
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
	// label N_GE_2
(Main.fibonacci$N_GE_2)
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
	// push constant 2
	@2
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// sub
	@SP
	AM=M-1
	D=M
	A=A-1
	M=M-D
	// call Main.fibonacci 1
	// empiler l'adresse de retour
	@Main$ret.1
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
	// goto Main.fibonacci
	@Main.fibonacci
	0;JMP
(Main$ret.1)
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
	// sub
	@SP
	AM=M-1
	D=M
	A=A-1
	M=M-D
	// call Main.fibonacci 1
	// empiler l'adresse de retour
	@Main$ret.2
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
	// goto Main.fibonacci
	@Main.fibonacci
	0;JMP
(Main$ret.2)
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

//code de ../08/FibonacciElement/Sys.vm
	// function Sys.init 0
(Sys.init)
	// push constant 4
	@4
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// call Main.fibonacci 1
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
	// goto Main.fibonacci
	@Main.fibonacci
	0;JMP
(Sys$ret.1)
	// label END
(Sys.init$END)
	// goto END
	@Sys.init$END
	0;JMP
