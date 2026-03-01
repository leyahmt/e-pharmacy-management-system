#Table creation:
import mysql.connector
con=mysql.connector.connect(host='localhost',user='root',password='password',database='project')
print(con)
cur=con.cursor()
cur.execute('CREATE TABLE PHARMACY(PRODUCT VARCHAR(50),TYPE VARCHAR(25),RACK LOCATION VARCHAR(25),STOCK INT(3),COST DECIMAL(5,2),EXPIRY DATE,PURPOSE VARCHAR (25))')
cur.close()
con.close()

#Function creation:
#1.To Add Products:
def add_product():
    x=int(input("ENTER THE NUMBER OF PRODUCTS TO BE ADDED: "))
    for k in range(1,x+1):
        name=input("ENTER PRODUCT NAME: ")
        types=input("ENTER PRODUCT TYPE: ")
        loc=input("ENTER LOCATION OF PRODUCT: ")
        stock=int(input("ENTER STOCK OF PRODUCT: "))
        cost=int(input("ENTER COST OF PRODUCT: "))
        expiry=input("ENTER EXPIRY DATE OF PRODUCT (YYYY-MM-DD): ")
        z="INSERT INTO PHARMACY VALUES('{}','{}','{}',{},{},'{}')".format(name,types,loc,stock,cost,expiry)
        cur.execute(z)
        con.commit()
#2.To Update/Delete Products: (MARINA)
def update_or_delete():
    def update_stock():
        n=input("ENTER PRODUCT NAME: ") 
        cur.execute("select product,stock from pharmacy where product='{}'".format(n))
        s=int(input ("ENTER NEW STOCK NO.: "))
        cur.execute("update pharmacy set stock={} where product='{}'".format(s,n))
        cur.execute("select product,stock from pharmacy where product='{}'".format(n))
        row=cur.fetchone()
        print("STOCK UPDATED SUCCESSFULLY: ",row)
        con.commit()
    def update_expiry():
        p=input("ENTER NAME OF PRODUCT: ") 
        newdate=input("ENTER NEW EXPIRY DATE(YYYY-MM-DD): ")
        cur.execute("update pharmacy set expiry='{}' where product='{}'".format(newdate,p)
        cur.execute("select product,expiry from pharmacy where product='{}'".format(p))
        row=cur.fetchone()
        print("EXPIRY UPDATED SUCCESSFULLY: ",row)
        con.commit()
    def delete_product():
        a=input("ENTER NAME OF PRODUCT TO BE DELETED: ")
        query="select*from pharmacy where product='{}'".format(a)
        cur.execute(query)
        row=cur.fetchone()
        print(row)
        query="delete from pharmacy where product='{}'".format(a)
        print("PRODUCT DELETED SUCCESSFULLY !")
        con.commit()
    while True:
        print("1- UPDATE STOCK NO. OF PRODUCT.")
        print("2- UPDATE EXPIRY DATE OF PRODUCT.")
        print("3- DELETE DETAILS OF PRODUCT.")
        choice=int(input("ENTER CHOICE(1/2/3): "))
        if choice==1:
            update_stock()
        elif choice==2:
            update_expiry()
        elif choice==3:
            delete_product()
        else:
            print("INVALID INPUT!")
        break

#3.To Search Product Details (by name/by expiry): (MARY)
def search():
    choose=input("SEARCH BY PRODUCT NAME (N) OR EXPIRY DATE (X) ?: ")
    if choose in "Nn":
         pname=input("ENTER NAME OF PRODUCT: ")
         y="select * from pharmacy where product='{}'".format(pname)
         cur.execute(y)
         data=cur.fetchall()
         for i in data:
             print(i)
    elif choose in "xX":
        pexpiry=input("ENTER EXPIRY DATE(YYYY-MM-DD): ")
        y="select * from pharmacy where expiry='{}'".format(pexpiry)
        cur.execute(y)
        data=cur.fetchall()
        for i in data:
            print(i)
    else:
        print("INVALID INPUT! TRY AGAIN.")
    break


#4.To Check Expiry (by drug name):
def check_expiry():
    product_name=input("ENTER NAME OF PRODUCT TO CHECK EXPIRY: ")
    y="SELECT PRODUCT,EXPIRY DATE FROM PHARMACY WHERE PRODUCT='{}'".format(product_name)
    cur.execute(y)
    data=cur.fetchone()
    print("PRODUCT: ",data[0])
    print("EXPIRY DATE: ",data[1])

#Menu Creation:
while True:
    print("****************** PHARMACY MANAGEMENT SYSTEM *******************)
    print("1- To Add Products.")
    print("2- To Delete/Update Product Details.")
    print("3- To Search Product Details (by product name/expiry).")
    print("4- To Check Expiry Date.")
    print("5- EXIT.")
    choice=int(input("ENTER YOUR CHOICE: "))
    if choice==1:
          add_product()
    elif choice==2:
        update_or_delete()
    elif choice==3:
        search()
    elif choice==4:
        check_expiry()
    elif choice==5:
        print("EXITING PROGRAM.")
    break
#END OF PROGRAM
