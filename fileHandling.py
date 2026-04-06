########## Copy of the file ############
with open("python.txt","r") as fh:
    with open("copy.txt","w") as fh1:
        for line in fh:
            fh1.write(line)


########## Department wise sum of sal ########
# 12,Pranav Wani,Analyst,34000
with open("employe.txt") as fh:
    d={}
    l=[]
    for line in fh:
        line=line.rstrip("\n").split(",")
        if line[-2] not in d.keys():
            d[line[-2]]=int(line[-1])
        else:
            d[line[-2]]=d[line[-2]]+int(line[-1])
print(d)



