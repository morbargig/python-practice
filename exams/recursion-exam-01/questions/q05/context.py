def show(n):
    if n == 0:
        print("stop")
        return
    print("call", n)
    show(n - 1)
    print("back", n)
