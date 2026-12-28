// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de test/etape2/pile.vm
	// push constant 17
	@17
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 17
	@17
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
	@pile$1
	D;JEQ
	@SP
	A=M-1
	M=0
	@pile$1.end
	0;JMP
(pile$1)
	@SP
	A=M-1
	M=-1
(pile$1.end)
	// push constant 17
	@17
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 16
	@16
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
	@pile$2
	D;JEQ
	@SP
	A=M-1
	M=0
	@pile$2.end
	0;JMP
(pile$2)
	@SP
	A=M-1
	M=-1
(pile$2.end)
	// push constant 20
	@20
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 10
	@10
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
	@pile$3
	D;JLT
	@SP
	A=M-1
	M=0
	@pile$3.end
	0;JMP
(pile$3)
	@SP
	A=M-1
	M=-1
(pile$3.end)
	// push constant 10
	@10
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 20
	@20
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
	@pile$4
	D;JLT
	@SP
	A=M-1
	M=0
	@pile$4.end
	0;JMP
(pile$4)
	@SP
	A=M-1
	M=-1
(pile$4.end)
	// push constant 10
	@10
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 20
	@20
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// gt
	@SP
	AM=M-1
	D=M
	A=A-1
	D=M-D
	@pile$5
	D;JGT
	@SP
	A=M-1
	M=0
	@pile$5.end
	0;JMP
(pile$5)
	@SP
	A=M-1
	M=-1
(pile$5.end)
	// push constant 5
	@5
	D=A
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
	// gt
	@SP
	AM=M-1
	D=M
	A=A-1
	D=M-D
	@pile$6
	D;JGT
	@SP
	A=M-1
	M=0
	@pile$6.end
	0;JMP
(pile$6)
	@SP
	A=M-1
	M=-1
(pile$6.end)
	// push constant 20
	@20
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 10
	@10
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// gt
	@SP
	AM=M-1
	D=M
	A=A-1
	D=M-D
	@pile$7
	D;JGT
	@SP
	A=M-1
	M=0
	@pile$7.end
	0;JMP
(pile$7)
	@SP
	A=M-1
	M=-1
(pile$7.end)
	// push constant 5
	@5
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
	// sub
	@SP
	AM=M-1
	D=M
	A=A-1
	M=M-D
	// push constant 12
	@12
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 10
	@10
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// and
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D&M
	// push constant 12
	@12
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 10
	@10
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// or
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D|M
	// push constant 6
	@6
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// neg
	@SP
	A=M-1
	M=-M
