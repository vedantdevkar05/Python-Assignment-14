CheckDivisibleBy5 = lambda no: True if(no % 5 == 0) else False

def main():
    value = int(input("Enter number : "))

    ans = CheckDivisibleBy5(value)
    print(ans)

if __name__ == "__main__":
    main()
