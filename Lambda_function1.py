cube = lambda no: no * no * no

def main():
    value = int(input("enter number : "))

    ans = cube(value)
    print("cube is : ",ans)

if __name__ == "__main__":
    main()