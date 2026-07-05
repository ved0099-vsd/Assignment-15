from functools import reduce

def main():
    Data = [1, 2, 3, 4, 5]

    Product = reduce(lambda x, y: x * y, Data)
    print(Product)

if __name__ == "__main__":
    main()