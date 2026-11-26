def record(request_id, status, secret):
    return {'request_id':request_id,'status':status}

if __name__ == '__main__':
    print(record('r1','ok','private'))
