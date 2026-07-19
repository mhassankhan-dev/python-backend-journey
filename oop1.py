class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def show_details(self):
        return(f'My name is {self.name} and roll no is {self.roll} .')
s=Student('Hasan',45)
print(s.name , s.roll)