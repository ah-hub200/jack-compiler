// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de ../07/SimpleAdd/SimpleAdd.vm
	// push constant 7
	@7
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 8
	@8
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
