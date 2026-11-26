def can_read(user, order, owners):
    return bool(user) and owners.get(order) == user

if __name__ == '__main__':
    print(can_read('u1','A1',{'A1':'u1'}))
