def order_status(order_id):
    orders = {'A1':'ready','A2':'preparing','A3':'shipped'}
    return {'order_id':order_id,'status':orders[order_id]} if order_id in orders else {'error':'unknown order'}

if __name__ == '__main__':
    print(order_status('A3'))
