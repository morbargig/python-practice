def main():
    price = int(input())
    payment = int(input())
    change = payment - price
    tens = change // 10
    left = change % 10
    fives = left // 5
    ones = left % 5
    print(tens)
    print(fives)
    print(ones)


if __name__ == "__main__":
    main()
