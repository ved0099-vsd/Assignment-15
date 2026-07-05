def main():
    Data = [1, 2, 3, 4, 5, 6]

    Odd = list(filter(lambda no: no % 2 != 0, Data))
    print(Odd)

if __name__ == "__main__":
    main()