#Create function
def Read():
    # Open file 'jagga.txt' in read mode
    f=open("jagga.txt","r")
    # Read lines from file into a list
    lines=f.readlines()
    for line in lines:
        d=line
        print(d,"\n")
    #Close file
    f.close()
    
#Creating function
def dictionary():
    #Creating an empty dictionary
    information = dict()
    # Open file 'jagga.txt' in read mode
    f = open("jagga.txt","r")
    #Empty List
    land =[] 
    for line in f:
        line = line.replace("\n","")
        line= line.split(",")
        land.append(line)
    for i in land:
        kitta = int(i[0])
        information[kitta] = i
    #Close file
    f.close()
    return information
