class Computer:
    def __init__(self):
        self.__max_price = 90000

    def sell(self):
        print("Selling Price:", self.__max_price)

    def setmaxprice(self, price):
        self.__max_price = price


c = Computer()

c.sell()

c.__max_price = 100000
c.sell()

c.setmaxprice(120000)
c.sell()
