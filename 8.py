def main():
    Data = [10, 15, 18, 30, 45, 50]

    Result = list(filter(lambda no: no % 3 == 0 and no % 5 == 0, Data))
    print(Result)

if __name__ == "__main__":
    main()