# declaring the instructions and their type in a set


R_TYPE = {"add", "sub", "slt", "sltu","xor", "sll","srl" ,"or" ,"and"}
I_TYPE = {"addi", "sltiu", "jalr"}
LOAD_TYPE = {"lw"}
S_TYPE = {"sw"}
B_TYPE = {"beq", "bne" , "blt","bge" ,"bltu" ,"bgeu"}
U_TYPE = {"lui", "auipc"}
J_TYPE = {"jal"}

# register_naming 
reg_dict={"zero" :"00000","ra":"00001","sp" :"00010","gp":"00011","tp":"00100","t0" :"00101","t1":"00110","t2":"00111","s0":"01000","fp":"01000","s1":"01001","a0" :"01010","a1":"01011","a2":"01100","a3":"01101","a4":"01110","a5":"01111","a6":"10000","a7":"10001","s2":"10010","s3":"10011","s4":"10100","s5":"10101","s6":"10110","s7":"10111","s8":"11000","s9":"11001","s10":"11010","s11":"11011","t3":"11100","t4":"11101","t5":"11110","t6":"11111"}

OPCODES = {"add": "0110011","sub": "0110011","sll": "0110011","slt": "0110011","sltu":"0110011","xor":"0110011","srl":"0110011","or":"0110011","and":"0110011","addi":"0010011","sltiu":"0010011","lw":"0000011","jalr":"1100111","sw":"0100011","beq":"1100011","bne":"1100011","blt":"1100011","bge":"1100011","bltu":"1100011","bgeu":"1100011","lui":"0110111","auipc":"0010111","jal":"1101111"}

FUNCT7 = {"add":"0000000","sub":"0100000","sll":"0000000","slt":"0000000","sltu":"0000000","xor":"0000000","srl":"0000000","or":"0000000","and":"0000000"}

FUNCT3={"add":"000","sub": "000","sll":"001","slt":"010","sltu":"011","xor":"100","srl":"101","or": "110","and":"111","addi":"000","sltiu":"011","lw": "010","jalr":"000","sw":"010","beq":"000","bne":"001","blt": "100","bge":"101","bltu":"110","bgeu":"111"}

def read_file(path):
    # This function reads an assembly file
    # and returns all lines without extra spaces

    file = open(path, "r") 
    lines = file.readlines()
    file.close()             
    clean_lines = []

    for line in lines:
        clean_lines.append(line.strip()) 
    return clean_lines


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
    

#building the label table 
def build_label_tabel(lines):
    label_dict={}#this will have labels
    pc_counter=0

    for line in lines:
        
        if line.strip()=="":
            continue
            
        elif ":" in line:
            label_part=line.split(":")[0].strip()
            label_dict[label_part]=pc_counter

            instruction_part=line.split(":")[1].strip()# if we have something like "loop:" instead "loop: add rd, rs1,rs2" then pc shouldn't increase
            if instruction_part=="":
                continue

        pc_counter+=4
    return label_dict 


# Parsing   
def parse_inst(line, line_number):

    #removing the labels

    if ":" in line:
        line=line.split(":")[1].strip()
    if len(line)==0:
        return None
    
    part=line.split(" ")
    opcode=part[0]

    operands=[] # this will contain all operands
    for x in line[len(opcode):].split(","):
        operands.append(x.strip())

    if len(operands)==0:# if we have nothing in operands
        return None
    
    inst= {"rd":None, "label":None, "rs1":None, "rs2":None, "type":None, "opcode":opcode, "line_no":line_number, "imm":None}
    
    try:
        if opcode in R_TYPE:
            #eg "add rd, rs1, rs2"
            inst["type"]="R"
            inst["rd"]=operands[0]
            inst["rs1"]=operands[1]
            inst["rs2"]=operands[2]

        elif opcode in I_TYPE:
            #eg "addi ,rd, rs1, imm"
            
            inst["type"]="I"
            inst["rd"]=operands[0]
            #jalr supports both jalr rd rs1 imm and jalr rd imm(rs1)
            if len(operands)==2 and "(" in operands[1] and ")" in operands[1]:
                imm_rs1=operands[1]
                
                idx_of_bracket_1=imm_rs1.index("(")
                idx_of_bracket_2=imm_rs1.index(")")

                inst["imm"]=imm_rs1[:idx_of_bracket_1]
                inst["rs1"]=imm_rs1[idx_of_bracket_1+1:idx_of_bracket_2]
            else: 
                inst["rs1"]=operands[1]
                inst["imm"]=operands[2]

        elif opcode in LOAD_TYPE:
            #eg "lw rd, imm(rs1)"
            inst["type"]="I"
            inst["rd"]=operands[0]
            imm_rs1=operands[1]
            imm=operands[1][:imm_rs1.index("(")]#immediate
            rs1=operands[1][imm_rs1.index("(")+1:imm_rs1.index(")")]#rs1
            inst["imm"]=imm
            inst["rs1"]=rs1
        
        elif opcode in S_TYPE:
            #eg "sw rs2, imm(rs1)"

            inst["type"]="S"
            inst["rs2"]= operands[0]
            offset_part=operands[1]
            imm =offset_part[:offset_part.index("(")]
            rs1=offset_part[offset_part.index("(")+1 : offset_part.index(")")]
            inst["rs1"]=rs1
            inst["imm"]=imm
        
        elif opcode in B_TYPE:
            #eg "beq rs1, rs2, label"

            inst["type"]="B"
            inst["rs1"]=operands[0]
            inst["rs2"]=operands[1]
            try:
                inst["imm"]=str(int(operands[2],0))
            except:
                inst["label"]=operands[2]
        
        elif opcode in U_TYPE:
            #eg "lui rd, imm"
            inst["type"]= "U"
            inst["rd"],inst["imm"]=operands

        elif opcode in J_TYPE:
            #eg "jal rd, label"
            
            inst["type"]="J"
            inst["rd"]=operands[0]
            try:
                inst["imm"]=str(int(operands[1],0))
            except:
                inst["label"]=operands[1]
        else:
            inst["type"]= "INVALID"
        return inst
    
    except:
        inst["type"]= "INVALID_SYNTAX"
        return inst


#Validation
def validate(inst,label_table ):
    
    # If we have invalid syntax then
    if inst["type"]=="INVALID_SYNTAX":
        return False, "Invalid Syntax"
    
    #Check opcode
    if inst["type"]=="INVALID":
        return False,"Invalid opcode"
    #Check rd register
    if inst["rd"]!= None:
        if inst["rd"] not in reg_dict:
            return False, "Invalid register"
    #Check rs1 register
    if inst["rs1"]!=None:
        if inst["rs1"] not in reg_dict:
            return False,"Invalid register"
    #Check rs2 register
    if inst["rs2"]!= None:
        if inst["rs2"] not in reg_dict:
            return False,"Invalid register"
    # Check immediate
    if inst["imm"] !=None:
        try:
            imm_val=int(inst["imm"])
        except:
            return False,"Invalid immediate"
        #check 12-bit range
        if inst["type"]=="I":
            if imm_val<-2048 or imm_val>2047:
                return False,"Immediate out of range"
        elif inst["type"]=="S":
            if imm_val<-2048 or imm_val>2047:
                return False,"Immediate out of range"
        elif inst["type"]=="B":
            if imm_val<-2048 or imm_val>2047:
                return False, "Immediate out of range"
        # check 20-bit range
        elif inst["type"]== "U":
            if imm_val<-524288 or imm_val>524287:
                return False,"Immediate out of range"
        elif inst["type"]=="J":
            if imm_val<-524288 or imm_val>524287:
                return False,"Immediate out of range"
    #Check label
    if inst["label"]!=None:
        if inst["label"] not in label_table:
            return False,"Label not found"
    return True,None


#Encoding
def encode(inst,label_table,pc):
    opcode=inst["opcode"]

    #For R type
    if inst["type"]=="R":
        funct7=FUNCT7[opcode]
        rs2=reg_dict[inst["rs2"]]
        rs1=reg_dict[inst["rs1"]]
        funct3=FUNCT3[opcode]
        rd=reg_dict[inst["rd"]]
        opcode_bin=OPCODES[opcode]

        return (funct7+rs2+rs1+funct3+rd+opcode_bin)
    
    #For I type
    elif inst["type"]=="I" and opcode!= "lw":
        imm=int_to_binary(int(inst["imm"]),12)
        rs1=reg_dict[inst["rs1"]]
        funct3=FUNCT3[opcode]
        rd=reg_dict[inst["rd"]]
        opcode_bin=OPCODES[opcode]

        return (imm+rs1+funct3+rd+opcode_bin)
    
    #For LOAD(lw)
    elif opcode=="lw":
        imm=int_to_binary(int(inst["imm"]),12)
        rs1=reg_dict[inst["rs1"]]
        funct3=FUNCT3[opcode]
        rd=reg_dict[inst["rd"]]
        opcode_bin=OPCODES[opcode]

        return (imm+rs1+funct3+rd+opcode_bin)
    
    #For B type
    elif inst["type"]=="B":
        #B-type offset can come from a label or numeric immediate
        if inst["label"] is not None:
            target_pc=label_table[inst["label"]]
            offset=target_pc-pc
        else:
            offset=int(inst["imm"])
        imm_bin=int_to_binary(offset,13)  #13 bits for branch
        #Rearranged format
        opcode_bin=OPCODES[opcode]
        imm_10_5 =imm_bin[2:8]
        imm_12=imm_bin[0]
        imm_11= imm_bin[1]
        imm_4_1=imm_bin[8:12]
        rs1=reg_dict[inst["rs1"]]
        funct3=FUNCT3[opcode]
        rs2 =reg_dict[inst["rs2"]]

        return(imm_12+imm_10_5+rs2+rs1+funct3+imm_4_1+imm_11 +opcode_bin)
    
    #U Type
    elif inst["type"]=="U":
        opcode_bin=OPCODES[opcode]
        imm=int(inst["imm"])
        imm_bin_ext=int_to_binary(imm, 20)
        rd=reg_dict[inst["rd"]]
        return (imm_bin_ext+rd+opcode_bin)

    # J type
    elif inst["type"]=="J":

        opcode_bin=OPCODES[opcode]
        #J-type offset can come from a label or numeic immediate
        if inst["label"] is not None:
            target_pc=label_table[inst["label"]]
            offset=target_pc-pc
        else:
            offset=int(inst["imm"])

        imm_bin=int_to_binary(offset,21)
        imm_20=imm_bin[0]
        imm_10_1=imm_bin[10:20]
        imm_11=imm_bin[9]
        imm_19_12=imm_bin[1:9]
        rd=reg_dict[inst["rd"]]

        return (imm_20+imm_10_1+imm_11+imm_19_12+rd+opcode_bin)
    
    # S type
    elif inst["type"]=="S":
        opcode_bin=OPCODES[opcode]
        funct3=FUNCT3[opcode]
        imm_val=int(inst["imm"])
        imm_bin=int_to_binary(imm_val, 12)
        rs2=reg_dict[inst["rs2"]]
        rs1=reg_dict[inst["rs1"]]
        imm_11_5=imm_bin[:7]
        imm_4_0=imm_bin[7:]
        return (imm_11_5+rs2+rs1+funct3+imm_4_0+opcode_bin)
    
    # else: error message
    else:
        raise Exception("Unsupported instruction type")
    

def is_virtual_halt(inst):#true if correct statement for virtual halt is given
    if inst["opcode"]=="beq" and inst["rs1"]=="zero" and inst["rs2"]=="zero" and inst["imm"]=="0" and inst["label"] ==None:
        return (True)
    else :
        return False
#we get last instruction via this so even if there are blank lines at the end we still get the output as the last written instruction    
def lastinst(lines):
    reversed_lines=reversed(lines)
    counter=len(lines)
    for line in reversed_lines:
        if line.strip()!="":
            return line,counter
        counter-=1

# main 
def main(input_file, output_file):
    lines = read_file(input_file)
    label_table = build_label_tabel(lines)
    error_list=[]
    output_list=[]
    pc_count=0
    line_no=1
    #cheking virtual halt
    line,error_at_line=lastinst(lines)
    if is_virtual_halt(parse_inst(line,error_at_line))==False:
        with open(output_file,"w") as f:
            f.write(f"Virtual halt missing at line {error_at_line}\n")#if no virtual halt found write this in the output file and return
        return 
    
    for line in lines:
        if line=="":
            line_no+=1
            continue
        inst=parse_inst(line,line_no)
        if inst ==None:
            line_no+=1
            continue
        result, error_type=validate(inst,label_table)
        if result == False:
            error_list.append(f"Error at line {line_no}: {error_type}")
            break
        binary= encode(inst,label_table,pc_count)
        output_list.append(binary)
        pc_count+=4
        line_no+=1

    #output
    
    with open(output_file,"w")as file:
        if len(error_list)!=0:
            for i in error_list:
                file.write(i + "\n")
        else:
            for j in output_list:
                file.write(j +"\n")

if __name__=="__main__":
    import sys
    main(sys.argv[1],sys.argv[2])


    