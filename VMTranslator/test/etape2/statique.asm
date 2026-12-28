// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de test/etape2/statique.vm
	// push constant 111
	@111
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 333
	@333
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// pop static 8
	@SP
	AM=M-1
	D=M
	@statique.8
	M=D
	// pop static 3
	@SP
	AM=M-1
	D=M
	@statique.3
	M=D
	// push static 8
	@statique.8
	D=M
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push static 3
	@statique.3
	D=M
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
