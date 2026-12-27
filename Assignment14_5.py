evenchk=lambda i : (i%2==0)

def main():
    u=int(input("enter number"))
    t=evenchk(u)

    if t==True:
        print("true")

    else:
        print("False")

if __name__=="__main__":
    main()
    
                    