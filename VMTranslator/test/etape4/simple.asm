// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de test/etape4/simple.vm
	// function Simple.simple 2
(Simple.simple)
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
	// push argument 1
	@1
	D=A
	@ARG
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
