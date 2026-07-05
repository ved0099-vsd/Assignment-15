from functools import reduce

def main():
    Data = [10, 25, 8, 45, 12]

    Maximum = reduce(lambda x, y: x if x > y else y, Data)
    print(Maximum)

if __name__ == "__main__":
    main()