def main():
    Data = ["Apple", "Orange", "Banana", "Cat", "Computer"]

    Result = list(filter(lambda word: len(word) > 5, Data))
    print(Result)

if __name__ == "__main__":
    main()