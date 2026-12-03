def main():
    price = int(input())
    quantity = int(input())
    payment = int(input())
    cost = price * quantity
    change = payment - cost
    tens = change // 10
    left = change % 10
    fives = left // 5
    ones = left % 5
    print(cost)
    print(tens)
    print(fives)
    print(ones)


if __name__ == "__main__":
    main()
