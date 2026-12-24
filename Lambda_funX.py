Addition = lambda no1, no2: no1 + no2

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    ans = Addition(value1, value2)
    print("Addition is :", ans)

if __name__ == "__main__":
    main()
