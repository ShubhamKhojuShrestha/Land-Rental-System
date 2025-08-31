import read
import write
import operations
import datetime

#Loading land information form dictionary
info = read.dictionary()
#Setting mainloop to true to continue the program till the user chooses to stop it
mainLoop = True
while mainLoop==True:
    print("------------------------------------------------------------------")
    print("                   TechnoPropertyNepal")
    print("------------------------------------------------------------------")
    print("                      Land Details ")
    print("------------------------------------------------------------------")
    #Displaying land details
    read.Read()
    print("------------------------------------------------------------------")
    #Taking input from user
    print("1) Rent.")
    print("2) Return.")
    print("3) Exit.")
    
    try:
        User_input = int(input("Enter your choice: "))
    except:
        print("Invalid Input!!!")
        continue
    #Renting land
    if User_input==1:
        name = input("Enter your Name: ")
        try:
            #Get the land ID and checking availability of land ID
            Land_Id = int(input("Enter the kita number you want to rent: "))
            kita = info.get(Land_Id,None)
            if kita[5] == " Not Available":
                print("please choose another kita this is already rented")
                continue
            else:
                month = int(input("Indicate how many months you would want to rent the property: "))
                print("Thankyou for renting!!!")
                time = operations.timenow()
                kita[5]= " Not Available"
                kita[6]= name
                kita[7]= month
                kita[8]= time
                info[Land_Id] = kita
                # Calculates the total price and generates an invoice
                price = kita[4]
                sum = operations.total(month,price)
                invoice = write.invoice(name,time,kita,sum)
                operations.Condition(info)
        except:
            print("Invalid input!!!")
            continue
    #Returing Land
    elif User_input==2:
        while True:
            name = input("Enter your Name: ")
            Land_Id = int(input("Enter the kita number you want to return: "))
            kita = info.get(Land_Id,None)
            time = operations.timenow()
            kita[5]= " Available"
            kita[6]= "None"
            kita[7]= "None" 
            kita[8]= "None"
            info[Land_Id] = kita 
            operations.Condition(info)
            # Calculates the total price and generates an invoice
            invoice = write.bill(name,time,kita,sum)
       
            print("Thank You For Returning!!!")
            # Ask user if the user wants to continue or exit
            choice = input("Do you want to continue y/n: ")
            if choice.lower()=="y":
               continue
            elif choice.lower()=="n":
              break
    #Exit
    elif User_input==3:
        print("Thank You, Please Vist us again!!!")
        mainLoop = False
    else:
        print("Error in Input!!!")
