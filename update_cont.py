with open("cont_book.csv","w") as cont_book:
     contact=cont_book.write("name,number\n")
while True:
    ques=int(input("1.add contact\n" 
                   "2.see all contacts\n" 
                   "3.exit:"))
    if (ques==1):
        name=input("enter name: ")
        number=input("enter number: ")
        contact=f"{name},{number}\n"
        with open("cont_book.csv","a") as save_cont:
             save=save_cont.write(contact)
        print("ALHAMDULILAH! saved")
    
    elif(ques==2):
        with open("cont_book.csv","r") as read_cont:
            see_cont=read_cont.read()
            print(see_cont)
    elif(ques==3):
        print("ALHAMDULILAH! ALLAH HAFIZZZ")
        break
    else:
        print("please chose from the option")

