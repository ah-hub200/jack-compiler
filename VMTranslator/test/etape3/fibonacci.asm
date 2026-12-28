// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de test/etape3/fibonacci.vm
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
	// pop pointer 1
	@SP
	AM=M-1
	D=M
	@4
	M=D
	// push constant 0
	@0
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop temp 0
	@SP
	AM=M-1
	D=M
	@5
	M=D
	// push constant 1
	@1
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop temp 1
	@SP
	AM=M-1
	D=M
	@6
	M=D
	// label BOUCLE
(fibonacci$BOUCLE)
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
	// push constant 0
	@0
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// eq
	@SP
	AM=M-1
	D=M
	A=A-1
	D=M-D
	@fibonacci$1
	D;JEQ
	@SP
	A=M-1
	M=0
	@fibonacci$1.end
	0;JMP
(fibonacci$1)
	@SP
	A=M-1
	M=-1
(fibonacci$1.end)
	// if-goto FIN
	@SP
	AM=M-1
	D=M
	@fibonacci$FIN
	D;JNE
	// push temp 0
	@5
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop that 0
	@0
	D=A
	@THAT
	D=D+M
	@R13
	M=D
	@SP
	AM=M-1
	D=M
	@R13
	A=M
	M=D
	// push temp 0
	@5
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push temp 1
	@6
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
	// push temp 1
	@6
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop temp 0
	@SP
	AM=M-1
	D=M
	@5
	M=D
	// pop temp 1
	@SP
	AM=M-1
	D=M
	@6
	M=D
	// push pointer 1
	@4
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
	// pop argument 0
	@0
	D=A
	@ARG
	D=D+M
	@R13
	M=D
	@SP
	AM=M-1
	D=M
	@R13
	A=M
	M=D
	// goto BOUCLE
	@fibonacci$BOUCLE
	0;JMP
	// label FIN
(fibonacci$FIN)
