min=lambda a,b: a<b

def main():
    w=int(input("Enter 1st number"))
    o=int(input("Enter 2nd number"))
    y=min(w,o)

    if y==True:
        print(f" {w} is minimum")
    else:
        print(f" {o} is the minimum")

if __name__=="__main__":
    main()            