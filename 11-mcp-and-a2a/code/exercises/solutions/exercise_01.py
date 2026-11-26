def allowed(name):
    return name in {'stock', 'price'}

if __name__ == '__main__':
    print(allowed('stock'), allowed('delete'))
