import datetime

def Condition(info):
    line=""
    for land in info.values():
        line = line+ land[0]+","+land[1]+","+land[2]+","+land[3]+","+land[4]+","+land[5]+","+land[6]+","+str(land[7])+","+str(land[8])+"\n"
    f = open("jagga.txt","w")
    f.write(line)
    f.close()

#Function to get current time
def timenow():
    time= str(datetime.datetime.now())
    return time

#Function Calculate the total rental cost
def total(month,price):
    sum1 = int(month) * int(price)
    return sum1

# Functio to apply fine
def fine(sum,time):
    fine = total * timenow
