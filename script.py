a=int(input())
while True:
    p=input()
    b=int(input())
    if p=="+":
        print("=")
        print(a+b)
        a=a+b
    elif p=="-":
        print("=")
        print(a - b)
        a = a - b
    elif p=="*":
        print("=")
        print(a * b)
        a = a * b
    elif p=="/":
        print("=")
        print(a / b)
        a = a / b