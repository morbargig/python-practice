# Buggy program for py.m02.cond.d01
# Read this file. Write the fix in exercise.py.


def main():
    score = int(input())
    if score >= 90:
        print("Excellent")
    if score >= 75:
        print("Good")
    if score >= 60:
        print("Pass")
    else:
        print("Fail")


if __name__ == "__main__":
    main()
