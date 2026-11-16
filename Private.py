class MyClass:
    def __init__(self):
        self.__privateVar = 10

    def __privMeth(self):
        print("This is a private method")

    def hello(self):
        print(self.__privateVar)

obj = MyClass()
obj._MyClass__privMeth()
obj.hello()

