def record(request_id, status, secret):
    # TODO: do not include secret
    return {}

if __name__ == '__main__':
    print(record('r1','ok','private'))
