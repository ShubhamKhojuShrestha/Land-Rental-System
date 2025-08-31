import datetime

def invoice(name,date,kita,total):
    line = ""
    #Create the bill content
    line = "----------Invoice of Renting----------" + line +"\n"+"Name of buyer: "+name+"\n"+"Rented on: "+ date+"\n"+ "Kitta number: "+ kita[0]+"\n"+"Total Price: "+ str(total)+"\n"+ "Name of city: "+kita[1]+"\n"+ "Direction of Land: "+kita[2]+"\n"+ "Area of land(Anna): "+kita[3]+"\n"+"Price Of Land: "+kita[4]
    #Generating a differet file for bill
    f = open(name+str(datetime.datetime.now()).replace(":","")+".txt","w")
    f.write(line)
    f.close()

def bill(name,date,kita,total):
    line = ""
    #Create the bill content
    line ="----------Invoice of Returning----------"+ line +"\n"+"Name of buyer: "+ name+"\n"+"Returned on: "+ date+"\n"+ "Kitta number: "+ kita[0]+"\n"+"Total Price: "+ str(total)+"\n"+ "Name of city: "+ kita[1]+"\n"+ "Direction of Land: "+kita[2]+"\n"+ "Area of land(Anna): "+kita[3]+"\n"+ "Price Of Land: "+kita[4]
    #Generating a differet file for bill
    f = open(name+str(datetime.datetime.now()).replace(":","")+".txt","w")
    f.write(line)
    f.close()
