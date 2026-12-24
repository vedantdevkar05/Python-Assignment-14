Minimum = lambda no1, no2: no1 if(no1 < no2) else no2

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    ans = Minimum(value1, value2)
    print("Minimum number is :", ans)

if __name__ == "__main__":
    main()
