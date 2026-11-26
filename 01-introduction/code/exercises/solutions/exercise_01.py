def stock(item):
    return {'coffee': 4, 'tea': 0}.get(item, 0)

if __name__ == '__main__':
    print(stock('tea'))
