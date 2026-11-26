def stock(item):
    return {'tea':3}.get(item,0)

def test_unknown():
    assert stock('unknown') == 0

if __name__ == '__main__':
    test_unknown()
    print('PASS')
