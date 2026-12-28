// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de test/etape3/deux/Un.vm
	// push constant 0
	@0
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop static 0
	@SP
	AM=M-1
	D=M
	@Un.0
	M=D
	// label BOUCLE
(Un$BOUCLE)
	// push static 0
	@Un.0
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
	// pop static 0
	@SP
	AM=M-1
	D=M
	@Un.0
	M=D
	// push static 0
	@Un.0
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 3
	@3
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
	@Un$1
	D;JLT
	@SP
	A=M-1
	M=0
	@Un$1.end
	0;JMP
(Un$1)
	@SP
	A=M-1
	M=-1
(Un$1.end)
	// if-goto BOUCLE
	@SP
	AM=M-1
	D=M
	@Un$BOUCLE
	D;JNE

//code de test/etape3/deux/Deux.vm
	// push constant 0
	@0
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop static 0
	@SP
	AM=M-1
	D=M
	@Deux.0
	M=D
	// label BOUCLE
(Deux$BOUCLE)
	// push static 0
	@Deux.0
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
	// pop static 0
	@SP
	AM=M-1
	D=M
	@Deux.0
	M=D
	// push static 0
	@Deux.0
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 5
	@5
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
	@Deux$1
	D;JLT
	@SP
	A=M-1
	M=0
	@Deux$1.end
	0;JMP
(Deux$1)
	@SP
	A=M-1
	M=-1
(Deux$1.end)
	// if-goto BOUCLE
	@SP
	AM=M-1
	D=M
	@Deux$BOUCLE
	D;JNE
