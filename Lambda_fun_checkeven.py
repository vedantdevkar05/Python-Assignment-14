CheckEven = lambda no: True if(no % 2 == 0) else False

def main():
    value = int(input("Enter number : "))

    ans = CheckEven(value)
    print(ans)

if __name__ == "__main__":
    main()
