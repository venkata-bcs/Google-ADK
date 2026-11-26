def add_item(cart, item):
    return [*cart, item]

if __name__ == '__main__':
    print(add_item(['tea'], 'coffee'))
