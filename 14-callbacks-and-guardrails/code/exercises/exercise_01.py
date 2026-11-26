def can_read(user, order, owners):
    # TODO: return True only for an owned order
    return False

if __name__ == '__main__':
    print(can_read('u1','A1',{'A1':'u1'}))
