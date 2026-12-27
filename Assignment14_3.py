max=lambda a,b: (a>b)

def main():
    i=int(input("enter 1st number"))
    j=int(input("Enter 2nd number"))
    c=max(i,j)

    if c==True:
        print(f" {i} is maximum")

    else:
        print( f"{j} is maxmimum")

if __name__=="__main__":
    main()            