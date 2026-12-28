// Bootstrap
    @256
    D=A
    @SP
    M=D


//code de ../07/StackTest/StackTest.vm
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
	@StackTest$1
	D;JEQ
	@SP
	A=M-1
	M=0
	@StackTest$1.end
	0;JMP
(StackTest$1)
	@SP
	A=M-1
	M=-1
(StackTest$1.end)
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
	@StackTest$2
	D;JEQ
	@SP
	A=M-1
	M=0
	@StackTest$2.end
	0;JMP
(StackTest$2)
	@SP
	A=M-1
	M=-1
(StackTest$2.end)
	// push constant 16
	@16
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
	@StackTest$3
	D;JEQ
	@SP
	A=M-1
	M=0
	@StackTest$3.end
	0;JMP
(StackTest$3)
	@SP
	A=M-1
	M=-1
(StackTest$3.end)
	// push constant 892
	@892
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 891
	@891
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
	@StackTest$4
	D;JLT
	@SP
	A=M-1
	M=0
	@StackTest$4.end
	0;JMP
(StackTest$4)
	@SP
	A=M-1
	M=-1
(StackTest$4.end)
	// push constant 891
	@891
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 892
	@892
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
	@StackTest$5
	D;JLT
	@SP
	A=M-1
	M=0
	@StackTest$5.end
	0;JMP
(StackTest$5)
	@SP
	A=M-1
	M=-1
(StackTest$5.end)
	// push constant 891
	@891
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 891
	@891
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
	@StackTest$6
	D;JLT
	@SP
	A=M-1
	M=0
	@StackTest$6.end
	0;JMP
(StackTest$6)
	@SP
	A=M-1
	M=-1
(StackTest$6.end)
	// push constant 32767
	@32767
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 32766
	@32766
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
	@StackTest$7
	D;JGT
	@SP
	A=M-1
	M=0
	@StackTest$7.end
	0;JMP
(StackTest$7)
	@SP
	A=M-1
	M=-1
(StackTest$7.end)
	// push constant 32766
	@32766
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 32767
	@32767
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
	@StackTest$8
	D;JGT
	@SP
	A=M-1
	M=0
	@StackTest$8.end
	0;JMP
(StackTest$8)
	@SP
	A=M-1
	M=-1
(StackTest$8.end)
	// push constant 32766
	@32766
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 32766
	@32766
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
	@StackTest$9
	D;JGT
	@SP
	A=M-1
	M=0
	@StackTest$9.end
	0;JMP
(StackTest$9)
	@SP
	A=M-1
	M=-1
(StackTest$9.end)
	// push constant 57
	@57
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 31
	@31
	D=A
	@SP
	A=M
	M=D
	@SP
	M=M+1
	// push constant 53
	@53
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
	// push constant 112
	@112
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
	// neg
	@SP
	A=M-1
	M=-M
	// and
	@SP
	AM=M-1
	D=M
	A=A-1
	M=D&M
	// push constant 82
	@82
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
	// not
	@SP
	A=M-1
	M=!M
