def main():
    Data = [1, 2, 3, 4, 5, 6, 8]

    Even = list(filter(lambda no: no % 2 == 0, Data))
    print(len(Even))

if __name__ == "__main__":
    main()