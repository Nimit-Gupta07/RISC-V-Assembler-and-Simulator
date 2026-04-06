import sys 
instr=[]
def load(path):
    with open(path,"r") as f:
        for line in f:
            line=line.strip()
            if line!=None:
                instr.append(int(line,2))

#breaking the instructions
def decode(line):
    opcode=line[25:32]
    rd=line[20:25]
    funct3=line[17:20]
    rs1=line[12:17]
    rs2=line[7:12]
    funct7=line[0:7]
    imm_i=line[0:12]
    imm_u=line[0:20]
    
    instructions={"opcode":opcode,"rd":rd,"funct3":funct3,"rs1":rs1,"rs2":rs2,"funct7":funct7,"imm_i":imm_i,"imm_u":imm_u}
    return instructions
    

def runner():
    pass

if __name__ == "__main__":
    load(sys.argv[1])
    with open(sys.argv[2], "w") as out:
        runner(out)