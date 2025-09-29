def display():
    print("1. ADDITION (+)")
    print("2. SUBTRACTOR (-)")
    print("3. DIVID(/)")
    print("4. MULTIPLICATOIN (*)")
    print("5. POWER (^) ")
    print("6. EXIT ")

def add():
    a=float(input("Enter the first Number : "))
    b=float(input("Enter the Second Number : "))
    c=a+b
    print("Add Two Number is ",a,"+",b,"=",c)

def subtraction():
    a=float(input("Enter the first Number : "))
    b=float(input("Enter the Second Number : "))
    c=a-b
    print("Subtraction Two Number is ",a,"-",b,"=",c)

def divid():
    a=float(input("Enter the first Number : "))
    b=float(input("Enter the Second Number : "))
    c=a/b
    print("Divided Two Number is ",a,"/",b,"=",c)

def multiple():
    a=float(input("Enter the first Number : "))
    b=float(input("Enter the Second Number : "))
    c=a*b
    print("Add Two Number is ",a,"*",b,"=",c)

def power():
    a=float(input("Enter the first Number : "))
    b=float(input("Enter the Second Number : "))
    c=a**b
    print("Power is ",a,"^",b,"=",c)


    

def main_fun():
    print("-------WELCOME TO TWO DIGIT CALCULATOR-----")
    while True:
        display()
        choice=int(input("Enter choice operation: "))
        if choice==1:
            add()
        elif choice==2:
            subtraction()
        elif choice==3:
            divid()
        elif choice==4:
            multiple()
        elif choice==5:
            power()
        elif choice==6:
            break
        else:
            print("Thank! you for  using the two digit calculator ")
            
main_fun()     
    
    
