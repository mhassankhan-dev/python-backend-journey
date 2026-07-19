class Secret_P:
    def __init__(self):
        self.__password="mypass123"
    def view_p(self):
        print(self.__password)
s=Secret_P()
s.view_p()
print(s.__password)