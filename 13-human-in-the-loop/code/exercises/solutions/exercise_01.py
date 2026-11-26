def approved(order_id, approved_id):
    return bool(order_id) and order_id == approved_id

if __name__ == '__main__':
    print(approved('A1','A2'), approved('A1','A1'))
