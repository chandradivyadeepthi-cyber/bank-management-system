from connection import DBconnection
conn_obj=DBconnection()
cursor=conn_obj.mydb.cursor()
class AllActions:
    def create_Account(self):
      name=input("enter name")
      mobile_number=int(input("enter your mobile number"))
      gender=input("Enter gender")
      city=input("enter city")
      balance=int(input("enter starting balance"))
      pin=int(input("enter the pin"))
      query="""insert into accounts_details(name,mobile_number,gender,city,balance,pin)values(%s,%s,%s,%s,%s,%s)"""
      cursor.execute(query,(name,mobile_number,gender,city,balance,pin))
      cursor.execute("""select max(account_number) from accounts_details""")
      accountnumber,=cursor.fetchone()
      print("Account created successfully with account number ",accountnumber)
      conn_obj.mydb.commit()
    def acnt_manipulation(self):
       option=0
       number=int(input("enter Your account number"))
       pin=int(input("enter your pin"))
       cursor.execute("SELECT * FROM accounts_details WHERE account_number=%s and pin=%s",
       (number,pin))
       result=cursor.fetchone()
       if result:
         while(option!=6):
           print("kindly choose the service\n1.check balance\n2.deposit\n3.withdraw\n4.Help\n5.mini statement\n6.change pin\n7.exit")
           option=int(input())
           if option==1:
               query="""select balance,name,mobile_number from accounts_details where account_number=%s"""
               cursor.execute(query,(number,))
               result=cursor.fetchone()
               print("customer name",result[1],"\nMobile number",result[2],"\n\nyour current bank balane is rupees",result[0])
               query="""insert into mini_statement(Account_number,action) values(%s,%s)"""
               cursor.execute(query,(number,'checkbalance'))
               conn_obj.mydb.commit()
           elif option==2:
              deposit=int(input("enter amount to deposit"))
              query="""update accounts_details set balance=balance+%s where account_number=%s"""
              cursor.execute(query,(deposit,number))
              print("₹",deposit,"deposited successfully")
              query="""insert into mini_statement(Account_number,action,amount) values(%s,%s,%s)"""
              cursor.execute(query,(number,'deposit',deposit))
              conn_obj.mydb.commit()
           elif option==3:
             withdraw=int(input("enter amount to withdraw"))
             cursor.execute("select balance from accounts_details where account_number=%s",(account_number,))
             balance,=cursor.fetchone()
             if balance<withdraw:
               query="""update accounts_details set balance=balance-%s where account_number=%s"""
               cursor.execute(query,(withdraw,number))
               print("₹",withdraw,"successfully withdrawed")
               query="""insert into mini_statement(Account_number,action,amount) values(%s,%s,%s)"""
               cursor.execute(query,(number,'withdraw',withdraw))
               conn_obj.mydb.commit()
             else:
                 print("sorry!Insufficient balance...withdraw failed")
           elif option==4:
              print("contact help desk team \n mobile number:6666666666")
           elif option==5:
              query="""select action,amount from mini_statement where account_number=%s limit 10;"""
              cursor.execute(query,(number,))
              for i in cursor.fetchall():
                 print(i[0],"==>",i[1])
           elif option==6:
                old_pin = int(input("please enter your old pin : "))
                if old_pin == pin:
                    new_pin = int(input("please enter new pin : "))
                    con_pin = int(input("please re-enter your new  pin : "))
                    if new_pin == con_pin :
                        cursor.execute("""update accounts_details set pin=%s where pin=%s""",(new_pin,old_pin))
                        print(f"pin updated successfully from {old_pin} to {new_pin}")
                    else:
                        print("pin doesn't match try again")
                else:
                    print("wrong pin ")
                conn_obj.mydb.commit()
           elif option==7:
              break
           else:
             print("Please enter a valid choice")
       else:
           print("OOPS!...Account doesn't exist with account number and pin ",number,pin)
    def transefering(self):
        print("Enter sender details")
        s_account_number =int(input("enter sender account number"))
        s_pin=int(input("enter sender pin number"))
        s_name=input("enter sender name ")
        amount=int(input("enter amount"))
        print("Enter reciever details")
        r_account_number =int(input("enter receiver account number"))
        r_name=input("enter sender name ")
        cursor.execute("SELECT * FROM accounts_details WHERE account_number=%s and pin=%s and name=%s",(s_account_number,s_pin,s_name))
        result1=cursor.fetchone()
        cursor.execute("SELECT * FROM accounts_details WHERE account_number=%s and name=%s",(r_account_number,r_name))
        result2=cursor.fetchone()
        if (result1 and result2):
           try:
               cursor.execute("update accounts_details set balance=balance-%s where account_number=%s",(amount,s_account_number))
               cursor.execute("update accounts_details set balance=balance+%s where account_number =%s",(amount,r_account_number))
               print("Transaction successfull")
               conn_obj.mydb.commit()
           except Exception as e:
                conn_obj.mydb.rollback()
                print("sorry!,Transaction unsuccessfull",e)        

