from bank_operations import AllActions
tobj=AllActions()
class MainData:
    print("Namaskar,Welcome to SBI BANK..........!!")
    while True:
      print("chooose an option")
      print("1.create an account\n 2.already have an account\n3.Trasnfer amount\n4.exit ")
      choice=int(input(""))
      if choice==1:
        tobj.create_Account()
      elif choice==2:
        tobj.acnt_manipulation()
      elif choice==3:
        tobj.transefering()
      elif choice==4:
        print("Thank You .........visit Again")
        break 
      else:
          print("Enter a valid option")
