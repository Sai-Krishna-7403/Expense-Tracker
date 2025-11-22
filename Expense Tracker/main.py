from Transaction_Management import *
import pandas as pd
import os
# authentication={"user_name":["sai","krish"],"password":["Sai@123","krish@123"]}

# df=pd.DataFrame(authentication)
# df.to_excel("Login_system.xlsx",index=False)
df=pd.read_excel("Login_system.xlsx")


if not os.path.exists("Login_system.xlsx"):
    authentication={"user_name":[],"password":[]}
    df=pd.DataFrame(authentication)
    df.to_excel("Login_system.xlsx",index=False)
else:
    user_login=input("Enter your user_name:")
    user_pw=input("Enter your password:")
    if ((df["user_name"] == user_login) & (df["password"] == user_pw)).any():
        
        obj=Transaction_Management()
        notExist=True
        while(notExist):
            print("1.add_income\n2.add_expense\n3.checkBalance\n4.View_all_transactions\n5.edit_transaction\n6.Filter_by_category\n7.filter_by_date\n8.income_vs_expense")
            choices=int(input("choose any one:"))
            match choices:
                case 1:
                    obj.add_income() 
                    print()
                case 2:
                    obj.add_expense()
                    print()
                case 3:
                    obj.checkBalance()
                    print()
                case 4:
                    obj.View_all_transactions()
                    print()
                case 5:
                    obj.edit_transaction()
                    print()
                case 6:
                    obj.Filter_by_category()
                    print()
                case 7:
                    obj.filter_by_date()
                    print()
                case 8:
                    obj.income_vs_expense()
                    print()
                case 9:
                    notExist=False
                case _:
                    print("oops! Nothing")
    else:
        signup=input("\t\t\t\tyour can sign up! press enter")
        if(signup==""):
            login=input("Enter the your user_name:")
            password=input("Enter the your password:")
            data={"user_name":[login],"password":[password]}
            d1=pd.read_excel("Login_system.xlsx")
            d2=pd.DataFrame(data) 
            df=pd.concat([d1,d2])
            df.to_excel("Login_system.xlsx",index=False)
            print("signed sucessfully")
            


