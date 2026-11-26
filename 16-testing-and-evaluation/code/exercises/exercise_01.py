def stock(item):
    return {'tea':3}.get(item,0)

def test_unknown():
    # TODO: assert unknown stock is zero
    pass

if __name__ == '__main__':
    test_unknown()
