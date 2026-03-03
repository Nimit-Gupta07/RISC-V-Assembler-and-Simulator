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
