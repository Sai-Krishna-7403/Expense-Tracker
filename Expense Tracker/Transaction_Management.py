import pandas as pd
import matplotlib.pyplot as plt
import datetime
import os
class Transaction_Management():
    
    def __init__(self):
       pass
    
    def save_balance(self):
        with open("income.txt", "w") as f:
            f.write(str(self.user_income))

    def add_income(self):
        self.retrive()
        user_in=float(input("Enter the Total income :"))
        try:
            if(user_in>0):
                self.user_income=user_in
                
                self.user_income+=self.users_income
                self.save_balance()
                return self.user_income
        except TypeError:
            print("enter the number only")

    def retrive(self):
        with open("income.txt","r") as file:
            reading_file=file.read()
            self.users_income=float(reading_file)
            print(self.users_income)
    
    def add_expense(self):
        self.retrive()
        now = datetime.datetime.now()
        timing=now.strftime("%H:%M %p")
        file_path="Transaction_statement.csv"
        print("which category you can entered\n1.Food\n2.Travel\n3.Bills\n4.Shopping\n5.Rent\n6.Others")
        if not os.path.exists(file_path):
            self.data={"cateory":[],"amount":[],"date":[],"Time":[]}
            df=pd.DataFrame(self.data)
            df.to_csv("Transaction_statement.csv",index=False)
        else:
            self.data=pd.read_csv("Transaction_statement.csv")
        choice=int(input("Enter your choices:(1 to 6) :"))
        try:
            match choice:
                case 1:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y")
                   
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Food","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case 2:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y") 
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Travel","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case 3:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y") 
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Bills","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case 4:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y") 
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Shopping","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case 5:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y") 
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Rent","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case 6:
                    amount=float(input("Enter your amount:"))
                    y=int(input("Enter year:"))
                    m=int(input("Enter month:"))
                    d=int(input("Enter day:"))
                    now = datetime.date(y,m,d)
                    formatted = now.strftime("%d-%m-%Y") 
                    if(self.user_income>=amount):
                        self.user_income-=amount
                        df=pd.DataFrame(self.data)
                        data_row=pd.DataFrame([{"cateory":"Others","amount":amount,"date":formatted,"Time":timing}])
                        file=pd.concat([df,data_row])
                        file.to_csv("Transaction_statement.csv",index=False)
                case _:
                    print("invalid choices")
        except Exception as e:
            print(e)
            
    def checkBalance(self):
        print("your balance",self.user_income)
        
    def View_all_transactions(self):
        df=pd.read_csv("Transaction_statement.csv",index_col="cateory")
        print(df)
        
    def edit_transaction(self):
        df=pd.read_csv("Transaction_statement.csv") 
        print("which category you can entered\n1.Food\n2.Travel\n3.Bills\n4.Shopping\n5.Rent\n6.Others")
        try:
            df["date"]=pd.to_datetime(df["date"], dayfirst=True, errors='coerce')
        except Exception as e:#value error Exception throw
            print(e)
        choice=int(input("Enter your choices:(1 to 6) :"))
        category_map = {
        1: "Food",
        2: "Travel",
        3: "Bills",
        4: "Shopping",
        5: "Rent",
        6: "Others"}
        category=category_map[choice]
        y=int(input("Enter year:"))
        m=int(input("Enter month:"))
        d=int(input("Enter day:"))
        now = datetime.date(y,m,d)
        start = pd.to_datetime(now)
        conditions=(df["cateory"]==category) & (df["date"]==start)
        newAmount=float(input("Enter the new amount:"))
        df.loc[conditions, "amount"] = newAmount
        df.to_csv("Transaction_statement.csv", index=False)
        print(df.loc[conditions])
    
    def Filter_by_category(self):
        df=pd.read_csv("Transaction_statement.csv")
        print(df.groupby("cateory")["Time"].count())
        
    def filter_by_date(self):
        df=pd.read_csv("Transaction_statement.csv")
        try:
            df["date"]=pd.to_datetime(df["date"], dayfirst=True, errors='coerce')
        except Exception as e:
            print(e)
        y1=int(input("Enter start year :"))
        m1=int(input("Enter start month:"))
        d1=int(input("Enter start day:"))
        nowstart = datetime.date(y1,m1,d1)
       
        y2=int(input("Enter End year :"))
        m2=int(input("Enter End month:"))
        d2=int(input("Enter End day:"))
        nowend = datetime.date(y2,m2,d2)
        
        start = pd.to_datetime(nowstart)
        end = pd.to_datetime(nowend)
        filtering=df[(df["date"]>=start) & (df["date"]<=end)]
        print(filtering)
    
    def income_vs_expense(self):
        with open("income.txt","r") as file:
            reading_file=file.read()
            self.user_income=float(reading_file)
        df=pd.read_csv("Transaction_statement.csv")
        print("which one your are tracking\n1.Track the expences\n2.check the difference between income and expense")
        choice=int(input("Enter your choices:"))
        match choice:
            case 1:
                dateofexp=list(df["date"])
                expense=list(df["amount"])
                plt.bar(dateofexp,expense)
                plt.show()
            case 2:
                totalexpense=df["amount"].sum()
                plt.bar(['Income', 'Expense'],[self.user_income,totalexpense],width=0.6)
                plt.tight_layout()
                plt.show()
            case _:
                print("invalid choice")