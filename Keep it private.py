class myclass:
    __privateVar = 27;

    def __privateMeth(self):
        print("I'm inside class myclass")

    def hello(self):
        print("Private variable value:", myclass.__privateVar) 

foo = myclass()
foo.hello()
