
class ATM():
    def __init__(self,account_holder,pin,balance=0):
        self.a_holder=account_holder
        self.p=pin
        self.b=balance
    def check_balance(self,entered_pin):
        self.e_p=entered_pin
        if self.p==self.e_p:
              print("Name:",self.a_holder)
              print("Balance:",self.b)
        else:
            print("Wrong pin")
    def deposit(self,amount,entered_pin):
        self.e_p=entered_pin
        if self.p == self.e_p:
             self.a=amount
             self.b=self.b+self.a
             print("Amount",self.a,"added successfully")
        else:
             print("Wrong Pin")
    def withdrawal(self,amount,entered_pin):
        self.e_p=entered_pin
        self.w_a=amount

        if self.p == self.e_p:
              if self.w_a>self.b:
                  print("You have insufficient balance")
              else:
                   self.b=self.b-self.w_a
                   print("Collect the amount",self.w_a)
        else:
            print("Wrong Input")

    def change_pin(self,old_pin,new_pin):
        self.e_p = old_pin
        if self.p == self.e_p:
           self.new_p=new_pin
           if pin==obj.p:
              self.p=self.new_p
              print("New pin is Assigned")
        else:
         print("Wrong Current Pin")
obj=ATM("Rahul",1456)
while True:
    print("ATM\n*******")
    print("1.Check Balance\n2.Deposit\n3.Withdraw\n4.Change Pin\n5.Exit")
    try:
         s = int(input("Enter Your Choice:"))
         assert 1<=s<=5 ," "
         if s!=5:
             pin = int(input("Enter the Pin:"))
             if s == 1:
                 obj.check_balance(pin)
             elif s == 2:
                 a = int(input("Enter the Amount:"))
                 obj.deposit(a, pin)
             elif s == 3:
                 a = int(input("Enter the Amount:"))
                 obj.withdrawal(a, pin)
             elif s == 4:
                 n_p = int(input("Enter the new Pin:"))
                 obj.change_pin(pin, n_p)
             else:
                 print("Wrong Choice")
                 break
             print("Do you want to continue(y/n):")
             ch = input()
             if ch == 'y':
                 continue
             elif ch == 'n':
                 break
             else:
                 print("Wrong Choice")


    except ValueError:
        print("Please Enter a correct Value")
    except AssertionError:
        print("Please Choose a correct option")
    else:
        break


