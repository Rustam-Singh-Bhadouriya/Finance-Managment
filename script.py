"""
Automation File for Entering Orders CLI Clean interface
"""


from Managment import Customer
from convert_csv import Convert_Csv
import pandas as pd

print("To Add new Data Enter 'N', For Free all User List Enter 'U', For Exit Enter 'E'")
while True:
    Inp = input("N/U/E: ")

    if Inp.lower() == 'n':
        User = input("Enter Name: ")
        date = input('Enter Date: DD/MM/YYYY: ')
        Orders = []
        
        print('Enter Orders')
        print('Write _ for Stop Orders')

        while True:
            ip = input('order: ')
            if ip != '_':
                Orders.append(ip.lower())
            else:
                break
        


        customer = Customer(User, date)
        customer.addOrder(Orders)
        Convert_Csv(customer.generateSummery())
        print('New Orders Added!')
    
    if Inp.lower() == 'u':
        try:
            data = pd.read_csv('Data2.csv')
            print(data)
            print('FOR MORE INFORMATION SEE DATA.CSV')
        except pd.errors.EmptyDataError:
            print("Nothing is There!")
    
    if Inp.lower() == 'e':
        print('Thank You!')
        break

