#create table invoices(PhoneNumber varchar(255),Pizza varchar(255),Ramen varchar(255),Samosa varchar(255),Cocacola varchar(255),Burger varchar(255),Sandwich varchar(255),TotalCost varchar(255))

import mysql.connector as mc

print("Press 1 to go to the Ordering Window \nPress 2 to View a Specific receipt of the Customer \nPress 3 to Delete a record using Customer Phone Number \n \n ")
n=int(input("Enter Your Choice :"))

if n==1:
    from tkinter import *
    import random
    import datetime
    import time
    import mysql.connector as mc


    root=Tk()
    root.geometry("3840x2160")
    root.title("Restaurant Management System")


    tops=Frame(root, width=1600,relief=SUNKEN)
    tops.pack(side=TOP)

    f1=Frame(root,width=800,height=700,relief=SUNKEN, bd=20)
    f1.pack(side=LEFT)

    f2=Frame(root,width=800,height=700,relief=SUNKEN,bg='white',bd=10)
    f2.pack(side=RIGHT)

    localtime=time.asctime()

    lblInfo=Label(tops, font=('helvetica',50),text="KENDRIYA VIDYALAYA RESTAURANT ",fg="black",bd=10)
    lblInfo.grid(row=0,column=0)

    lblInfo=Label(tops,font=('arial',20,'bold'),text=localtime,fg="pink",bd=10)
    lblInfo.grid(row=1,column=0)
    def Ref():
        
        phn=rand.get()
            
        if (Pizza.get()==""):
            CoPizza=0
        else:
            CoPizza=int(Pizza.get())
        
        if (Ramen.get()==""):
            CoRamen=0
        else:
            CoRamen=int(Ramen.get())

        if (Samosa.get()==""):
            CoSamosa=0
        else:
            CoSamosa=int(Samosa.get())

        if (Cocacola.get()==""):
            CoD=0
        else:
            CoD=int(Cocacola.get())
            
        if (Burger.get()==""):
            CoBurger=0
        else:
            CoBurger=float(Burger.get())

            
        if (Sandwich.get()==""):
            CoSandwich=0
        else:
            CoSandwich=float(Sandwich.get())

                       
        CostofPizza =CoPizza * 120
        CostofCocacola=CoD * 25
        CostofRamen = CoRamen* 150
        CostofSamosa = CoSamosa * 30
        CostBurger = CoBurger* 140
        CostSandwich=CoSandwich * 180
        

        TotalCost=(CostofPizza+CostofCocacola+CostofRamen+CostofSamosa+CostBurger+CostSandwich)
     
        FinalCost ="Rs. "+str (TotalCost)


        Total.set(FinalCost)

        
    rand = StringVar()
    Pizza=StringVar()
    Ramen=StringVar()
    Samosa=StringVar()
    Total=StringVar()
    Cocacola=StringVar()
    Burger=StringVar()
    Sandwich=StringVar()

    lblnote= Label(tops, font=('arial', 16,'bold'),text="NOTE: Please add a zero against the food item not ordered by the customer.")
    lblnote.grid(row=2, column=0)

    lblReference= Label(f1, font=('arial', 16,'bold'),text="Phone Number",bd=40)
    lblReference.grid(row=0, column=0)
    txtReference=Entry(f1, font=('arial',16),textvariable=rand,bg="white",bd=10, justify='right')
    txtReference.grid(row=0,column=1)

    lblPizza= Label(f1, font=('arial', 16,'bold'),text="Pizza (Rs.120)",bd=40)
    lblPizza.grid(row=1, column=0)
    txtPizza=Entry(f1, font=('arial',16),textvariable=Pizza,bg="white",justify='right',bd=10)
    txtPizza.grid(row=1,column=1)


    lblRamen= Label(f1, font=('arial', 16,'bold'),text="Ramen (Rs.150)",bd=40)
    lblRamen.grid(row=2, column=0)
    txtRamen=Entry(f1, font=('arial',16),textvariable=Ramen,bg="white",justify='right',bd=10)
    txtRamen.grid(row=2,column=1)


    lblSamosa= Label(f1, font=('arial', 16,'bold'),text="Samosa (Rs.30)",bd=40)
    lblSamosa.grid(row=3, column=0)
    txtSamosa=Entry(f1, font=('arial',16),textvariable=Samosa,bg="white",justify='right',bd=10)
    txtSamosa.grid(row=3,column=1)


    lblCocacola= Label(f1, font=('arial', 16,'bold'),text="Coca-cola (Rs.25)",bd=40)
    lblCocacola.grid(row=0, column=2)
    txtCocacola=Entry(f1, font=('arial',16),textvariable=Cocacola,bg="white",justify='right',bd=10)
    txtCocacola.grid(row=0,column=3)

    lblBurger= Label(f1, font=('arial', 16,'bold'),text="Burger (Rs.140)",bd=40)
    lblBurger.grid(row=1, column=2)
    txtBurger=Entry(f1, font=('arial',16),textvariable=Burger,bg="white",justify='right',bd=10)
    txtBurger.grid(row=1,column=3)


    lblSandwich= Label(f1, font=('arial', 16,'bold'),text="Sandwich (Rs.180)",bd=40)
    lblSandwich.grid(row=2, column=2)
    txtSandwich=Entry(f1, font=('arial',16),textvariable=Sandwich,bg="white",justify='right',bd=10)
    txtSandwich.grid(row=2,column=3)


    lblTotalCost= Label(f1, font=('arial', 16,'bold'),text="Total Cost",bd=40)
    lblTotalCost.grid(row=3, column=2)
    txtTotalCost=Entry(f1, font=('arial',16),textvariable=Total,bg="powder blue",bd=10, justify='right')
    txtTotalCost.grid(row=3,column=3)
    
    #RECEIPT#########################################################################################
    lblReference= Label(f2, font=('arial', 16),text="Reference:", bg='white')
    lblReference.grid(row=0, column=0)
    txtReference=Label(f2, font=('arial',16),textvariable=rand,bg="white",width=20)
    txtReference.grid(row=0,column=1)

    lblPizza= Label(f2, font=('arial', 16),text="Pizza:", bg='white')
    lblPizza.grid(row=1, column=0)
    txtPizza=Label(f2, font=('arial',16),textvariable=Pizza,bg="white",width=20)
    txtPizza.grid(row=1,column=1)

    lblRamen= Label(f2, font=('arial', 16),text="Ramen:", bg='white')
    lblRamen.grid(row=2, column=0)
    txtRamen=Label(f2, font=('arial',16),textvariable=Ramen,bg="white",width=20)
    txtRamen.grid(row=2,column=1)

    lblSamosa= Label(f2, font=('arial', 16),text="Samosa:", bg='white')
    lblSamosa.grid(row=3, column=0)
    txtSamosa=Label(f2, font=('arial',16),textvariable=Samosa,bg="white",width=20)
    txtSamosa.grid(row=3,column=1)

    lblCocacola= Label(f2, font=('arial', 16),text="Coca-cola:", bg='white')
    lblCocacola.grid(row=4, column=0)
    txtCocacola=Label(f2, font=('arial',16),textvariable=Cocacola,bg="white",width=20)
    txtCocacola.grid(row=4,column=1)

    lblBurger= Label(f2, font=('arial', 16),text="Burger:", bg='white')
    lblBurger.grid(row=5, column=0)
    txtBurger=Label(f2, font=('arial',16),textvariable=Burger,bg="white",width=20)
    txtBurger.grid(row=5,column=1)

    lblSandwich= Label(f2, font=('arial', 16),text="Sandwich:", bg='white')
    lblSandwich.grid(row=6, column=0)
    txtSandwich=Label(f2, font=('arial',16),textvariable=Sandwich,bg="white",width=20)
    txtSandwich.grid(row=6,column=1)

    lblTotalCost= Label(f2, font=('arial', 16),text="Total Cost:", bg='white')
    lblTotalCost.grid(row=7, column=0)
    txtTotalCost=Label(f2, font=('arial',16),textvariable=Total,bg="white", width=20)
    txtTotalCost.grid(row=7,column=1)

    lblsalutation=Label(f2, font=('arial',16), text="Do visit again :)", bg='white')
    lblsalutation.grid(row=8, column=1)


    def qexit():
        root.destroy()

    btntotal=Button(f1,padx=16,pady=8,fg="black",font=('arial',16),width=10,text="Total",bg="pink",command=Ref)
    btntotal.grid(row=6,column=1)
    btnexit=Button(f1,padx=16,pady=8,fg="black",font=('arial',16),width=10,text="Exit",bg="pink",command=qexit)
    btnexit.grid(row=6,column=2)

    
    def reset():
        Pizza.set("")
        Ramen.set("")
        Samosa.set("")
        Cocacola.set("")
        Total.set("")
        rand.set("")
        Burger.set("")
        Sandwich.set("")


    btnreset=Button(f1,padx=16,pady=8,fg="black",font=('arial',16),width=10,text="Reset",bg="pink",command=reset)
    btnreset.grid(row=6,column=3)


    def save():
        mycon=mc.connect(host="localhost", user="root", password="root",database="receipts")
        cursor=mycon.cursor()
        r=rand.get()
        p=Pizza.get()
        n=Ramen.get()
        sa=Samosa.get()
        co=Cocacola.get()
        b=Burger.get()
        sand=Sandwich.get()
        total=Total.get()
        s='INSERT INTO invoices values(%s,%s,%s,%s,%s,%s,%s,%s)'
        t=[r,p,n,sa,co,b,sand,total]
        cursor.execute(s,t)
        mycon.commit()
        print("Data  Inserted")
        mycon.close()

    btnsave=Button(f1,padx=16,pady=8,fg="black",font=('arial',16),width=10,text="save",bg="pink",command=save)
    btnsave.grid(row=7,column=3)
elif n==2:
    mycon=mc.connect(host="localhost", user="root", password="root",database="receipts")
    cursor=mycon.cursor()
    phnno=int(input("Enter Phone No : "))
    print()
    s="select * from invoices where Phonenumber=%s;"
    t=[phnno]
    cursor.execute(s,t)
    data=cursor.fetchall()
    print("Customer Mobile No :",str(data[0][0]))
    print("Pizza" + "  " + "Ramen" + "   " + "Samosa" + " " + "Cocacola"+ "  "  + "Burger"+ " " + "Sandwich"+ "  " +  "Total Amount")
    for i in data:
        print(str(data[0][1]) + " \t " + str(data[0][2]) + "  \t " + str(data[0][3]) + " \t " + str(data[0][4])+ " \t "  + str(data[0][5])+ " \t " + str(data[0][6])+ " \t " +  str(data[0][7]))
    mycon.commit()
    mycon.close()
elif n==3:
    mycon=mc.connect(host="localhost", user="root", password="root",database="receipts")
    cursor=mycon.cursor()
    phnno=int(input("Enter Customer Mobile Number To Delete the Customer"))
    s="delete from invoices where Phonenumber=%s"
    t=[phnno]
    cursor.execute(s,t)
    mycon.commit()
    mycon.close()
    print("Record Deleted...")
else:
    print("Your Choice is Invalid")

