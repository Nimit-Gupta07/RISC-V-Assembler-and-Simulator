import sys 
instr=[]
def load(path):
    with open(path,"r") as f:
        for line in f:
            line=line.strip()
            if line!=None:
                instr.append(int(line,2))


def runner():
    pass
if __name__ == "__main__":
    load(sys.argv[1])
    with open(sys.argv[2], "w") as out:
        runner(out)