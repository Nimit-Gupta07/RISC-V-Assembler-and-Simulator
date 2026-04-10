import sys 
instr=[]
def load(path):
    with open(path,"r") as f:
        for line in f:
            line=line.strip()
            if line!="":
                instr.append(line)

#PC and Virtual halt
VIRTUAL_HALT="00000000000000000000000001100011"
PC=0

mem={}

#sign extend(to be completed)
def extend(string1):
    k= len(string1)
    binr=0
    for i in range(0,k):
        ing = int(string1[i])
        binr = binr + ing *(2**(k-i-1))
    if string1[0]=="1":
        binr = binr- (2**k)
    return binr

#breaking the instructions
def decode(line):
    opcode=line[25:32]
    rd=int(line[20:25],2)
    funct3=int(line[17:20],2)
    rs1=int(line[12:17],2)
    rs2=int(line[7:12],2)
    funct7=int(line[0:7],2)
    imm_i=extend(line[0:12])
    imm_u=int(line[0:20],2)
    
    instructions={"opcode":opcode,"rd":rd,"funct3":funct3,"rs1":rs1,"rs2":rs2,"funct7":funct7,"imm_i":imm_i,"imm_u":imm_u}
    return instructions

# made the registers
register=[0]*32
register[2]=0x0000017C#declare stack pointer
def reg_write(rd,val):
    if rd!=0:
        if val>2**31-1:
            val=extend(int_to_binary(val, 32))#taking first 32 bits  
        elif val<-2**31:
            val=extend(int_to_binary(val, 32))#taking first 32 bits 
        register[rd]=val


def complement_of_2(binary_str):
    ones_complement = ""
    for i in binary_str:
        if i == '0':
            ones_complement += '1'
        else:
            ones_complement += '0'
    rslt = ""
    carry = 1
    for j in reversed(ones_complement):
        total = int(j) + carry
        rslt = str(total % 2) + rslt
        carry = total // 2
    return rslt[-len(binary_str):]

#using compliment_of_2 to find binary of any integer
def int_to_binary(value, bits):
    binary = ""
    if value>=0:
        if value == 0:
            for i in range (bits):
                binary = "0" + binary
            return binary
        while value !=0:
            remder= value%2
            binary = str(remder)+ binary
            value =value//2
        str_len=len(binary)
        for i in range (bits):
            if i>=str_len:
                binary = "0" + binary
        if len(binary)> bits:
            binary =binary[-bits:]
            return binary
        else:
            return binary
    else:
        value = value * (-1)
        while value !=0:
            remder= value%2
            binary = str(remder)+ binary
            value =value//2
        str_len=len(binary)
        for i in range (bits):
            if i>=str_len:
                binary = "0" + binary
        if len(binary)> bits:
            binary =binary[-bits:]
        p=complement_of_2(binary)
        return  p


def execute_r(f):
    x=register[f["rs1"]]
    y=register[f["rs2"]]
    f3,f7=f["funct3"], f["funct7"]

    if f3==0 and f7==0:#add
        result=x+y
    elif f3==0 and f7==32:#sub
        result=x-y
    elif f3==7 and f7==0:#and
        result=x&y
    elif f3==6 and f7==0:#or
        result=x|y
    elif f3==4 and f7==0:#xor
        result=x^y
    elif f3==1 and f7==0:#sll
        result=x*2**(y%32)
    elif f3==5 and f7==0:#srl
        if x<0:
            x=int(int_to_binary(x,32),2)#producing positive integer equivalents of negative number by treating signed binaries as unsigned 
        result =x//2**(y%32)
    elif f3==2 and f7==0:#slt
        if x<y:
            result =1
        else: result=0
    elif f3==3 and f7==0:#stlu
        if x<0:
            x=int(int_to_binary(x,32),2)#producing positive integer equivalents of negative number by treating signed binaries as unsigned 
        if y<0:
            y=int(int_to_binary(y,32),2)#producing positive integer equivalents of negative number by treating signed binaries as unsigned 
        result=int(x<y)
    else:
        result=0
    reg_write(f["rd"],result)

def execute_lui(f):
    shifted=f["imm_u"]*(2**12)#shifted by 12 0s in terms of binary
    reg_write(f["rd"],shifted)#practically storing upper 20 as lowe 12 are 0


def execute_branch(f,line):
    global PC
    bdec= line[0]+line[24]+line[1:7]+line[20:24]+'0'
    imm=extend(bdec)
    a=register[f["rs1"]]
    b=register[f["rs2"]]
    f3 =f["funct3"]
    if f3==0:  #beq
        cond= (a==b)
    elif f3==1: #bne
        cond=a!=b
    elif f3==4:  #blt
        cond=a<b 
    elif f3==5:  #bge
        cond=(a>=b)
    elif f3==6:  #bltu
        cond= (int(int_to_binary(a,32),2)) < (int(int_to_binary(b,32),2))
    elif f3==7:  #bgeu
        cond = (int(int_to_binary(a,32),2)) >= (int(int_to_binary(b,32),2))
    else:
        cond=False
    if cond:
        PC+=imm
    else:
        PC+=4


def execute_auipc(f):
    shifted=f["imm_u"]*(2**12)#shifted by 12 0s in terms of binary
    reg_write(f["rd"],PC+shifted)

def execute_jal(f,line):
    global PC
    immj=line[0]+line[12:20]+line[11]+line[1:11]+str(0)
    reg_write(f["rd"],PC+4)
    PC=PC+extend(immj)

def execute_jalr(f):
    global PC
    pastpc=PC
    imm=f["imm_i"]
    reg_write(f["rd"],pastpc+4)
    if PC%2==0:#making lsb 0
        PC-=1
    PC=register[f["rs1"]]+imm


def hexConv(n,width=8):
    if(n==0):
        return "0"*width 
    result=""
    while(n>0):
        rem=n%16
        if(rem==10):
            digit='A'
        elif(rem==11):
            digit='B'
        elif(rem==12):
            digit='C'
        elif(rem==13):
            digit='D'
        elif(rem==14):
            digit='E'
        elif(rem==15):
            digit='F'
        else:
            digit=str(rem)
        result = digit + result
        n=n//16
    while len(result) < width:
        result = "0" + result
    
    return result

def validMem(addr):#checks for addr within stack range or memeory range
    return(
        0x00010000<=addr<=0x0001007F or 0x00000100<=addr<=0x0000017F)

def ex_load(f):
    addr=extend(int_to_binary((register[f["rs1"]]+f["imm_i"]), 32))#overflow handelling taking upper 32 bits only
    if (addr<0) :
        return ("HALT",f"Error: Can not have negative memory address, memory access error in load at PC=0x{hexConv(PC)}")
    if (addr%4 !=0):
        return ("HALT",f"Error: misaligned memory access at address 0x{hexConv(addr)} during load at PC=0x{hexConv(PC)}")
    if not validMem(addr):
        return ("HALT",f"Error: invalid memory access at address 0x{hexConv(addr)} during load at PC=0x{hexConv(PC)}")
    
    reg_write(f["rd"],mem.get(addr,0))
    return(None,None)
    
def ex_store(f, inst):
    imm=extend(inst[0:7] +inst[20:25])
    addr=extend(int_to_binary((register[f["rs1"]] +imm), 32))#overflow handelling taking upper 32 bits only
    if (addr<0) :
        return ("HALT",f"Error: Can not have negative memory address, memory access error in store at PC=0x{hexConv(PC)}")
    if (addr%4!=0):
        return ("HALT", f"Error: misaligned memory access at address 0x{hexConv(addr)} during store at PC=0x{hexConv(PC)}")
    if not validMem(addr):
        return ("HALT", f"Error: invalid memory access at address 0x{hexConv(addr)} during store at PC=0x{hexConv(PC)}")

    mem[addr]= register[f["rs2"]]
    return (None, None)

def ex_i(f):
    rs1=register[f["rs1"]]
    imm=f["imm_i"]
    funct3= f["funct3"]

    if funct3==0:
        reg_write(f["rd"], rs1 + imm)

    elif funct3==3:
        rs1_u=int(int_to_binary(rs1,32),2)
        imm_u=int(int_to_binary(imm,32), 2)
        reg_write(f["rd"],1 if rs1_u < imm_u else 0)

def print_state():#obtaining PC value and register values at any instance
    PC_and_stat_of_regs="0b"+int_to_binary(PC,32)
    for regs in register:
        PC_and_stat_of_regs=PC_and_stat_of_regs+" "+"0b"+int_to_binary(regs,32)
    fstring=PC_and_stat_of_regs+"\n"
    return fstring
def pmem():#each memory address and its value at, if anything is not present at that address then 0
    fstring=""
    for i in range(32):
        addr=0x00010000+i*4
        fstring+="0x"+hexConv(addr)+":0b"+int_to_binary(int(mem.get(addr,0)),32)+"\n"
    return fstring

def runner(out):
    global PC
    while True:
        line=instr[PC//4]
        try:
            f=decode(line)
            op=f["opcode"]
        except:
            sys.stderr.write(f"Error: INVALID LINE AT PC ADDRESS 0x {hexConv(PC)}")
            return

        # execute an instruction
        #increment pc
        #print the output
        result=None
        err=None
        if op=="0010011":
            ex_i(f)
        elif op=="0110011":
            execute_r(f)
        elif op=="0000011":
            result,err=ex_load(f)
        elif op=="0100011":
            result,err=ex_store(f,line)
        elif op=="0110111":
            execute_lui(f)
        elif op=="1100011":
            execute_branch(f,line)
        elif op=="0010111":
            execute_auipc(f)
        elif op=="1101111":
            execute_jal(f,line)
        elif op=="1100111":
            execute_jalr(f)
        else:
            sys.stderr.write(f"Error: INVALID OPCODE AT PC ADDRESS 0x {hexConv(PC)}")
            return        
        if result=="HALT":
            sys.stderr.write(err+"\n")
            return
        if op not in ["1100011","1101111","1100111"]:
            PC=PC+4
        regprinter=print_state()
        out.write(regprinter)
        if(line==VIRTUAL_HALT):
            break
    memprinter=pmem()
    out.write(memprinter)

        


if __name__ == "__main__":
    load(sys.argv[1])
    with open(sys.argv[2], "w") as out:
        runner(out)
