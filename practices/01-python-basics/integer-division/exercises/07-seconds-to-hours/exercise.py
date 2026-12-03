def main():
    total = int(input())
    hours = total // 3600
    left = total % 3600
    minutes = left // 60
    seconds = left % 60
    print(hours, minutes, seconds)


if __name__ == "__main__":
    main()
