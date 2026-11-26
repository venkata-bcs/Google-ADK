def valid_attempts(n):
    return type(n) is int and 1 <= n <= 3

if __name__ == '__main__':
    print(valid_attempts(3), valid_attempts(4))
