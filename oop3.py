class Car:
    def __init__(self,make,year):
        self.make=make
        self.year=year
    def start_engine(self):
        print(f'Car make is {self.make} and year is {self.year} and Engine is Running')
c=Car('Toyota',2027)
c.start_engine()   