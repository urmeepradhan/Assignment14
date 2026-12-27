divichk=lambda i : (i%5==0)

def main():
    u=int(input("enter number"))
    t=divichk(u)

    if t==True:
        print("True")
    else:
        print("False")    

if __name__=="__main__":
    main()
    