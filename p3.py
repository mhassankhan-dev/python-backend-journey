def get_total(numbers=[10,20,30]):
    for n in numbers:
        n=n+n
        return(n)
s=get_total()
print(s)