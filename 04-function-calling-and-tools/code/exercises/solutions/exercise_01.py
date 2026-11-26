def total(price: int, quantity: int) -> dict:
    if price < 0 or quantity < 0:
        return {'error': 'negative input'}
    return {'total': price * quantity}

if __name__ == '__main__':
    print(total(20, 3))
