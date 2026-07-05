def main():
    Data = [1, 2, 3, 4, 5, 6]

    Even = list(filter(lambda no: no % 2 == 0, Data))
    print(Even)

if __name__ == "__main__":
    main()