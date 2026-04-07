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
#to be completed
def print_state(out):
    pass

def execute_i(f):
    pass
def execute_r(f):
    pass
def execute_load(f):
    pass
def execute_store(f):
    pass
def execute_lui(f):
    pass
def execute_branch(f,line):
    pass
def execute_auipc(f):
    pass
def execute_jal(f,line):
    pass
def execute_jalr(f):
    pass


    

def runner(out):
    global PC
    while True:
        line=instr[PC//4]
        f=decode(line)
        op=f["opcode"]
        
        # execute an instruction
        #increment pc
        #print the output
        result=None
        
        if op=="0010011":
            execute_i(f)
        elif op=="0110011":
            execute_r(f)
        elif op=="0000011":
            result=execute_load(f)
        elif op=="0100011":
            result=execute_store(f)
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
        if result=="HALT":
            return
        if op not in ["1100011","1101111","1100111"]:
            PC=PC+4
        print_state(out)
        if(line==VIRTUAL_HALT):
            break

        


if __name__ == "__main__":
    load(sys.argv[1])
    with open(sys.argv[2], "w") as out:
        runner(out)