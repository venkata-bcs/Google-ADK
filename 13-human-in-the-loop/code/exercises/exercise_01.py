def approved(order_id, approved_id):
    # TODO: compare nonempty order IDs
    return False

if __name__ == '__main__':
    print(approved('A1','A2'), approved('A1','A1'))
