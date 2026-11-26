def stock(item):
    return {'coffee': 4, 'tea': 0}.get(item, 0)

def reply(item):
    return f'{item}: {stock(item)} available'

if __name__ == '__main__':
    print(reply('coffee'))
