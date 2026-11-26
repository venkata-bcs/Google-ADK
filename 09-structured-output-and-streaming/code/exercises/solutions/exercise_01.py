def valid(quantity):
    return type(quantity) is int and quantity > 0

if __name__ == '__main__':
    print(valid(3))
