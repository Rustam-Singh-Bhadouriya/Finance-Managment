# Finance Managment File for storing user Data
class Customer:
    def __init__(self, name : str, date : str):
        self.Order_list = []
        self.Cust_name = name
        self.Summery = {}
        self.date = date


    def addOrder(self, order : list):
        # self.Order_list += order
        for items in order:
            self.Order_list.append(items)



    def _getcount(self, arg : str):
        count = 0
        for items in self.Order_list:
            if items == arg:
                count += 1

        return count


    def generateSummery(self):
        # temp = list(set(self.Order_list))
        self.Summery = {
            "Customer Name" : self.Cust_name,
            "Orders" : self.Order_list,
            "Date" : self.date
        }

        return self.Summery


if __name__ == "__main__":
    c1 = Customer("bla bla bla", '10/31/2024')

