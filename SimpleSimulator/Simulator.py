import sys 
instr=[]
def load(path):
    with open(path,"r") as f:
        for line in f:
            line=line.strip()
            if line!=None:
                instr.append(line)

#PC and Virtual halt
VIRTUAL_HALT="00000000000000000000000001100011"
PC=0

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
    

def runner(out):
    global PC
    while True:
        line=instr[PC//4]
        f=decode[line]
        op=f["opcode"]
        
        # execute an instruction
        #increment pc
        #print the output

        if(line==VIRTUAL_HALT):
            break

        


if __name__ == "__main__":
    load(sys.argv[1])
    with open(sys.argv[2], "w") as out:
        runner(out)