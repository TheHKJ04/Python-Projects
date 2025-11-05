# -*- coding: utf-8 -*-
"""
Created on Wed Dec 27 19:26:18 2023

@author: HIMAN
"""

import pandas as pd
from os import path
import matplotlib.pyplot as plt

# Initialize global lists
l_booked = []
l_available = []
c_booked = []
can_tick = []
can_tick1 = []
l_booked1 = []
c_booked1 = []
cha = []
Uid = []
loop = []

def back():
    print("\nPRESS M TO GO TO MAIN MENU\nPRESS W TO GO TO WELCOME MENU\nPRESS E TO EXIT ")
    ch = input("\nPlease enter your choice: ").lower()
    if ch == "m":
        c_booked.clear()
        main()
    elif ch == "w":
        c_booked.clear()
        wel_come()
    elif ch == "e":
        c_booked.clear()
        exit()
    else:
        print("\t\t\t\t\tPLEASE ENTER CORRECT CHOICE ")
        back()
        
def df1():
    k1 = pd.Series(["1_Available","2_Available","3_Available","4_Available","5_Available"], index=("C1","C2","C3","C4","C5"))
    k2 = pd.Series(["6_Available","7_Available","8_Available","9_Available","10_Available"], index=("C1","C2","C3","C4","C5"))
    k3 = pd.Series(["11_Available","12_Available","13_Available","14_Available","15_Available"], index=("C1","C2","C3","C4","C5"))
    k4 = pd.Series(["16_Available","17_Available","18_Available","19_Available","20_Available"], index=("C1","C2","C3","C4","C5"))
    k5 = pd.Series(["21_Available","22_Available","23_Available","24_Available","25_Available"], index=("C1","C2","C3","C4","C5"))
    df1 = pd.DataFrame([k1,k2,k3,k4,k5], index=("R1","R2","R3","R4","R5"))
    df1.to_csv("cinema1.csv", index=False)
    
def df2():
    df2 = pd.read_csv('cinema1.csv')
    df2.to_csv("cinema3.csv", index=False)

def rem_cust():
    def x():
        if path.exists('cinema2.csv'):
            df2 = pd.read_csv('cinema2.csv')
            UID = int(input("Please enter Your Aadhaar Card Number-"))
            l = len(df2)
            for a in range(l):
                if df2.iloc[a,6] == UID:
                    cust_no = int(input("Enter your customer number to delete your account:- "))
                    if df2.iloc[a,0] == cust_no:
                        df3 = df2.drop(labels=a, axis=0)  # Fixed: Drop correct row
                        df3.to_csv("cinema2.csv", index=False)
                        print("Your account is deleted successfully...!")
                        break
                    else:
                        print("\n\t\t\t\t\t\tEntered Customer number is wrong!!")
                        cust_no = int(input("Enter your customer number to delete your account:- "))
                    break
                else:
                    loop.append(a)
                    m = len(loop)
                    if m == l-1:
                        print("\n\t\t\t\t\tAadhar Card Number Is Wrong!!")
                        x()
        else:
            print("File is not created yet, this website is used first time")
    x()

def wel_come():
    print("\n==================================================================================")
    print("\t\t\t\t\t---- WELCOME TO BOOKMY SHOW PORTAL ----")
    print("==================================================================================\n")
    print("1. To Create Account")
    print("2. To Delete Account")
    print("3. Already have Account")
    print("----------------------------------------------------------------------------------")

    def wel():
        try:
            choice = int(input("Please select your choice: "))
            if choice == 1:
                add_cust()
            elif choice == 2:
                def pas1():
                    pas = input("Please Enter The Password: ")
                    if pas == 'abc123':
                        rem_cust()
                    else:
                        print("\n\t\t\t\t\tPassword entered is wrong!!")
                        pas1()
                pas1() 
            elif choice == 3:
                def x():
                    if path.exists('cinema2.csv'):
                        df2 = pd.read_csv('cinema2.csv')
                        UID = int(input("Please enter Your Aadhaar Card Number-"))
                        l = len(df2)
                        for a in range(l):
                            if df2.iloc[a,6] == UID:
                                cust_no = int(input("Enter your customer number to verify your account:- "))
                                if df2.iloc[a,0] == cust_no:
                                    main()
                                    break
                                else:
                                    print("\n\t\t\t\t\t\tEntered Customer number is wrong!!")
                                    cust_no = int(input("Enter your customer number to verify your account:- "))
                                break
                            else:
                                loop.append(a)
                                m = len(loop)
                                if m == l-1:
                                    print("\n\t\t\t\t\tAadhar Card Number Is Wrong!!")
                                    x()
                    else:
                        print("This file is not created yet!! Create accounts first.")
                        add_cust()
                x() 
            else:
                print("\t\tPlease enter correct choice!!")
                wel()
        except ValueError:
            print("\t\tPlease enter a valid number!!")
            wel()
    wel()

def add_cust():
    print("\n\t\tPlease provide following information to create account:\n")
    if path.exists('cinema2.csv'):
        df2 = pd.read_csv('cinema2.csv')
        l = len(df2)
        c_no = df2.iloc[(l-1),0] + 1
    else:
        c_no = 1

    name = input("Please enter name of customer:- ")
    city = input("Please enter your city:- ")

    # Mobile number validation
    while True:
        mobile = input("Please enter your mobile number:- ")
        if len(mobile) == 10 and mobile.isdigit():
            break
        print("\n\t\t\t\t\tYour Mobile number must be exactly 10 digits!!")

    # Aadhar card validation
    while True:
        uid = input("Please enter your aadhar card number:- ")
        if len(uid) == 12 and uid.isdigit():
            break
        print("\n\t\t\t\t\tYour aadhar card number must be exactly 12 digits!!")

    # Gender validation
    while True:
        Gender = input("Enter M for Male and F for Female and O for Other:- ").upper()
        if Gender == 'M':
            Gender = "Male"
            break
        elif Gender == 'O':
            Gender = 'Other'
            break
        elif Gender == 'F':
            Gender = "Female"
            break
        print("Please enter correctly (M/F/O)")

    # Age validation
    while True:
        try:
            age = int(input("Enter Your Age- "))
            if 0 < age < 150:  # Reasonable age range
                break
            print("Please enter a valid age (1-150)")
        except ValueError:
            print("Please enter a valid number for age")

    # Create customer record
    dic1 = {
        'customer_NUMBER': [c_no],
        'NAME': [name],
        'CITY': [city],
        'AGE': [age],
        'GENDER': [Gender],
        'MOBILE': [mobile],
        'UID': [uid],
        'Total₹_Tickets': [0],
        'Total₹_food Items': [0],
        'MOVIE': [0]
    }
    df1 = pd.DataFrame(dic1)

    if path.exists('cinema2.csv'):
        df3 = pd.concat([df2, df1], ignore_index=True)
        df3.to_csv('cinema2.csv', index=False)
    else:
        df1.to_csv('cinema2.csv', index=False)

    print("\n==================================================================================")
    print("Congratulations.....! Your account is successfully created.")
    print("Your Customer number is - ", c_no)
    print("==================================================================================")
    main()

def update(n):
    df1 = pd.read_csv("cinema1.csv")
    for a in range(5):
        for b in range(5):
            if df1.iloc[a,b] == str(n)+"_Available":
                df1.iloc[a,b] = "Booked"
                df1.to_csv("cinema1.csv", index=False)

def update1(n):
    df1 = pd.read_csv("cinema3.csv")
    for a in range(5):
        for b in range(5):
            if df1.iloc[a,b] == str(n)+"_Available":
                df1.iloc[a,b] = "Booked"
                df1.to_csv("cinema3.csv", index=False)

def book():
    df1 = pd.read_csv("cinema1.csv")
    load_booked()
    print("\n********************************************************************************")
    print("\t\t\t\t\t\t\t----SEATS AVAILABILITY----")
    print("********************************************************************************\n")
    print(df1)
    
    def rebook():
        try:
            n = int(input("Please enter number of tickets you want to book: "))
            if n <= 0:
                print("\t\t\t\t\tPlease enter a positive number!!")
                rebook()
                return

            amount = 0
            total = 0
            l = len(l_booked)
            p = 25-l
            
            if n > p:
                print("SORRY, WE ONLY HAVE", p, "SEATS LEFT")
                rebook()
                return

            for a in range(n):
                print("\nPlease enter seat Number", a+1, " that you want to book: ")
                b = int(input())
                if b in l_booked:
                    print("\t\t\tThis seat is already booked!! ")
                    print("\t\tPlease select only from available seats.\n")
                    # Reset booked seats
                    for i in c_booked:
                        df1 = pd.read_csv("cinema1.csv")
                        counter = 0
                        for a in range(5):
                            for b in range(5):
                                counter += 1
                                if counter == i:
                                    df1.iloc[a,b] = str(i)+"_Available"
                                    df1.to_csv("cinema1.csv", index=False)
                    book()
                    break
                else:
                    update(b)
                    c_booked.append(b)
                    l_booked.append(b)

            df1 = pd.read_csv('cinema2.csv')
            l = len(df1)
            amount = 50 * n
            total = total + amount
            current_ticket_total = df1.iloc[(l-1), 7]
            total1 = current_ticket_total + total
            df1.iloc[(l-1), 7] = total1
            df1.iloc[(l-1), 9] = "Prithviraj"
            df1.to_csv("cinema2.csv", index=False)
            
            print("\nFollowing Tickets are booked successfully For The Movie Prithviraj!!")
            print(c_booked)
            print("\nTotal payment to be paid is -₹", total)

        except ValueError:
            print("\t\t\t\t\tPlease enter a valid number!!")
            rebook()

    rebook()
    back()

def book1():
    df1 = pd.read_csv("cinema3.csv")
    load_booked1()
    print("********************************************************************************")
    print("\t\t\t\t\t\t\t----SEATS AVAILABILITY----")
    print("********************************************************************************\n")
    print(df1)
    
    def rebook1():
        try:
            n = int(input("Please enter number of tickets you want to book: "))
            if n <= 0:
                print("\t\t\t\t\tPlease enter a positive number!!")
                rebook1()
                return

            amount = 0
            total = 0
            l = len(l_booked1)
            p = 25-l
            
            if n > p:
                print("\t\t\t\t\tSORRY, WE ONLY HAVE", p, "SEATS LEFT")
                rebook1()
                return

            for a in range(n):
                print("\nPlease enter seat Number", a+1, " that you want to book: ")
                b = int(input())
                if b in l_booked1:
                    print("\t\t\tThis seat is already booked!! ")
                    print("\t\tPlease select only from available seats.\n")
                    # Reset booked seats
                    for i in c_booked1:
                        df1 = pd.read_csv("cinema3.csv")
                        counter = 0
                        for a in range(5):
                            for b in range(5):
                                counter += 1
                                if counter == i:
                                    df1.iloc[a,b] = str(i)+"_Available"
                                    df1.to_csv("cinema3.csv", index=False)
                    book1()
                    break
                else:
                    update1(b)
                    c_booked1.append(b)
                    l_booked1.append(b)

            df1 = pd.read_csv('cinema2.csv')
            l = len(df1)
            amount = 50 * n
            total = total + amount
            current_ticket_total = df1.iloc[(l-1), 7]
            total1 = current_ticket_total + total
            df1.iloc[(l-1), 7] = total1
            df1.iloc[(l-1), 9] = "RRR"
            df1.to_csv("cinema2.csv", index=False)
            
            print("\nFollowing Tickets are booked successfully For The Movie RRR!!")
            print(c_booked1)
            print("\nTotal payment to be paid is -₹", total)

        except ValueError:
            print("\t\t\t\t\tPlease enter a valid number!!")
            rebook1()

    rebook1()
    back()

def load_booked():
    df1 = pd.read_csv("cinema1.csv")
    counter = 0
    for a in range(5):
        for b in range(5):
            counter += 1
            if df1.iloc[a,b] == "Booked":
                l_booked.append(counter)

def load_booked1():
    df1 = pd.read_csv("cinema3.csv")
    counter = 0
    for a in range(5):
        for b in range(5):
            counter += 1
            if df1.iloc[a,b] == "Booked":
                l_booked1.append(counter)

def cancel_ticket(j):
    df1 = pd.read_csv("cinema1.csv")
    counter = 0
    for a in range(5):
        for b in range(5):
            counter += 1
            if counter == j:
                df1.iloc[a,b] = str(j)+"_Available"
                df1.to_csv("cinema1.csv", index=False)
    print("\n\t\t\t\tFOLLOWING SEATS ARE CANCELLED SUCCESSFULLY!!") 
    print(can_tick)
    back()

def cancel_ticket1(j):
    df1 = pd.read_csv("cinema3.csv")
    counter = 0
    for a in range(5):
        for b in range(5):
            counter += 1
            if counter == j:
                df1.iloc[a,b] = str(j)+"_Available"
                df1.to_csv("cinema3.csv", index=False)
    print("\n\t\t\t\tFOLLOWING SEATS ARE CANCELLED SUCCESSFULLY!!") 
    print(can_tick1) 
    back()

def cancel():
    try:
        n1 = int(input("Please enter number of seats to cancel booking for: "))
        if n1 <= 0:
            print("\t\t\t\t\tPlease enter a positive number")
            cancel()
            return

        load_booked()
        if n1 > len(l_booked):
            print("\t\t\t\t\tPLEASE ENTER A VALUE LESS THAN OR EQUAL TO", len(l_booked))
            cancel()
            return

        for a in range(n1):
            print("Please enter seat number", a+1, " to cancel ticket: ")
            b = int(input())
            if b not in l_booked:
                print("\n\t\t\t\t\tINCORRECT VALUE ENTERED\n")
                cancel()
                return
            can_tick.append(b)
        cancel_ticket(b)

    except ValueError:
        print("\t\t\t\t\tPlease enter a valid number!!")
        cancel()

def cancel1():
    try:
        n1 = int(input("Please enter number of seats to cancel booking for: "))
        if n1 <= 0:
            print("\t\t\t\t\tPlease enter a positive number")
            cancel1()
            return

        load_booked()
        if n1 > len(l_booked):
            print("\t\t\t\t\tPLEASE ENTER A VALUE LESS THAN OR EQUAL TO", len(l_booked))
            cancel1()
            return

        for a in range(n1):
            b = int(input("Please enter seat number to cancel ticket: "))
            if b not in l_booked:
                print("\n\t\t\t\t\tINCORRECT VALUE ENTERED\n")
                cancel1()
                return
            can_tick1.append(b)
        cancel_ticket1(b)

    except ValueError:
        print("\t\t\t\t\tPlease enter a valid number!!")
        cancel1()

def avail():
    df1 = pd.read_csv("cinema1.csv")
    print()
    print(df1)
    print("TO BOOK TICKETS\nEnter Y for Yes\nEnter N for No")
    
    def av():
        n = input("Please Enter Your Choice: ").lower()
        if n == "y":
            book()
        elif n == "n":
            back()
        else:
            print("\t\t\t\t\tPlease Enter Y or N !!")
            av()
    av()

def avail1():
    df1 = pd.read_csv("cinema3.csv")
    print()
    print(df1)
    print("TO BOOK TICKETS\nEnter Y for Yes\nEnter N for No")
    
    def av1():
        n = input("Please Enter Your Choice: ").lower()
        if n == "y":
            book()
        elif n == "n":
            back()
        else:
            print("\t\t\t\t\tPlease Enter Y or N !!")
            av1()
    av1()

def graphical_display():
    pas = input("Please Enter The Password: ")
    if pas == 'abc123':
        print("\n1. TO DISPLAY CITY-CUSTOMER ANALYSIS") 
        print("2. TO DISPLAY GENDER-CUSTOMER ANALYSIS") 
        print("3. TO DISPLAY AGE-CUSTOMER ANALYSIS") 
        
        def graph():
            try:
                n = int(input("Please enter your choice: "))
                if n == 1:
                    df5 = pd.read_csv('cinema2.csv')
                    a = df5['CITY'].value_counts() 
                    plt.figure(figsize=(10, 6))
                    plt.title("CITY-CUSTOMER ANALYSIS")
                    plt.bar(a.index, a.values, width=0.1, color='Red', edgecolor='Green', linewidth=3, linestyle='--')
                    plt.xlabel('Cities----->')
                    plt.ylabel('Frequency of customers----->')
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    plt.show()
                elif n == 2:
                    df5 = pd.read_csv('cinema2.csv')
                    a = df5['GENDER'].value_counts() 
                    plt.figure(figsize=(8, 6))
                    plt.title("GENDER-CUSTOMER ANALYSIS")
                    plt.bar(a.index, a.values, width=0.1, color='Red', edgecolor='Green', linewidth=3, linestyle='--')
                    plt.xlabel('Gender')
                    plt.ylabel('Frequency of customers----->')
                    plt.tight_layout()
                    plt.show()
                elif n == 3:
                    df5 = pd.read_csv('cinema2.csv')
                    a = df5['AGE'].value_counts() 
                    plt.figure(figsize=(12, 6))
                    plt.title("AGE-CUSTOMER ANALYSIS")
                    plt.bar(a.index, a.values, width=0.1, color='Red', edgecolor='Green', linewidth=3, linestyle='--')
                    plt.xlabel('Age')
                    plt.ylabel('Frequency of customers----->')
                    plt.tight_layout()
                    plt.show()
                else:
                    print("\t\t\tPlease enter a number between 1 and 3!!")
                    graph()
            except ValueError:
                print("\t\t\tPlease enter a valid number!!")
                graph()
        graph()
    else:
        print("\t\t\tIncorrect password!!")
        graphical_display()
    back()

def order():
    print("\nFollowing Products Types Are Available - \n")
    print("----------------------------------------------------------------------------------")
    print("1. Coke Big Price- ₹60/-")
    print("2. Coke Small Price - ₹30/-")
    print("3. Popcorn Big Price- ₹50/-")
    print("4. Popcorn Small Price- ₹25/-")
    print("5. Chocolate Ice Cream Price- ₹40/-")
    print("6. Vanilla Ice Cream Price- ₹35/-")
    print("7. Desert Ice Cream Cup Price- ₹30/-")
    print("----------------------------------------------------------------------------------")
    
    try:
        n = int(input("Please select how many type of products you want to purchase: "))
        if n <= 0:
            print("\t\t\t\t\tPlease enter a positive number")
            order()
            return

        amount = 0
        total = 0
        orders = []  # To keep track of ordered items

        for a in range(n):
            try:
                x = int(input("Please select your choice (1-7): "))
                if x < 1 or x > 7:
                    print("\t\t\t\tPlease enter a number between 1 and 7")
                    continue

                y = int(input("Please enter quantity: "))
                if y <= 0:
                    print("\t\t\t\tPlease enter a positive quantity")
                    continue

                if x == 1:
                    amount = 60 * y
                    orders.append(f"{y} Big Coca cola")
                elif x == 2:
                    amount = 30 * y
                    orders.append(f"{y} Small coca cola")
                elif x == 3:
                    amount = 50 * y
                    orders.append(f"{y} Big popcorn")
                elif x == 4:
                    amount = 25 * y
                    orders.append(f"{y} small popcorn")
                elif x == 5:
                    amount = 40 * y
                    orders.append(f"{y} Chocolate Ice Cream")
                elif x == 6:
                    amount = 35 * y
                    orders.append(f"{y} Vanilla Ice Cream")
                elif x == 7:
                    amount = 30 * y
                    orders.append(f"{y} Desert Cup Ice Cream")

                total += amount

            except ValueError:
                print("\t\t\t\tPlease enter valid numbers!")
                continue

        if orders:  # Only if we have valid orders
            print("\nItems you have purchased are:")
            for item in orders:
                print(item)
            print(f"Total payment to be paid is - ₹{total}")

            # Update the customer's food purchase total in database
            df1 = pd.read_csv('cinema2.csv')
            l = len(df1)
            current_food_total = df1.iloc[(l-1), 8]
            total1 = current_food_total + total
            df1.iloc[(l-1), 8] = total1
            df1.to_csv("cinema2.csv", index=False)

    except ValueError:
        print("\t\t\t\tPlease enter a valid number!")
        order()

    back()

def main():
    print("\n==================================================================================")
    print("\t\t\t\t\t\t\t---THIS IS MAIN MENU---")
    print("==================================================================================\n")
    print("\n1. TO BOOK TICKETS(₹50 Per Ticket)")
    print("2. TO CANCEL TICKETS")
    print("3. TO CHECK AVAILABILITY")
    print("4. TO ORDER FOOD ITEMS")
    print("5. TO DISPLAY GRAPHICAL REPORT")
    print("6. TO EXIT")
    print("----------------------------------------------------------------------------------")

    def recall():
        try:
            choice = int(input("Select your choice: \n"))
            if choice == 1:
                print("1. In Screen One\nMovie Name: PRITHVIRAJ\nDate: 10 November, 2023\nTime: 11am-2pm")
                print("\n2. In Screen Two\nMovie Name: RRR\nDate: 10 November, 2022\nTime: 11am-2pm")
                try:
                    n = int(input("\nEnter your choice to book (1 or 2): \n"))
                    if n == 1:
                        book()
                    elif n == 2:
                        book1()
                    else:
                        print("\t\t\tPlease Enter 1 or 2")
                        recall()
                except ValueError:
                    print("\t\t\tPlease enter a valid number!")
                    recall()
            elif choice == 2:
                try:
                    n = int(input("1. In Screen One\n2. In Screen Two\nEnter your screen number: \n"))
                    if n == 1:
                        cancel()
                    elif n == 2:
                        cancel1()
                    else:
                        print("\t\t\tPlease Enter 1 or 2")
                        recall()
                except ValueError:
                    print("\t\t\tPlease enter a valid number!")
                    recall()
            elif choice == 3:
                try:
                    n = int(input("1. In Screen One\n2. In Screen Two\nEnter screen number: \n"))
                    if n == 1:
                        avail()
                    elif n == 2:
                        avail1()
                    else:
                        print("\t\t\tPlease Enter 1 or 2")
                        recall()
                except ValueError:
                    print("\t\t\tPlease enter a valid number!")
                    recall()
            elif choice == 4:
                order()
            elif choice == 5:
                graphical_display()
            elif choice == 6:
                print("\n\t\t\t\t\t\t\t---THANKS FOR VISITING---")
                exit()
            else:
                print("\t\tPlease enter a number between 1 and 6!!\n")
                recall()
        except ValueError:
            print("\t\tPlease enter a valid number!!\n")
            recall()
    recall()

def exit():
    print("\n\t\t\t\t\t\t\t---THANKS FOR VISITING---")

def call():
    if not path.exists("cinema1.csv"):
        df1()
    if not path.exists("cinema3.csv"):
        df2()

if __name__ == "__main__":
    call()
    wel_come()