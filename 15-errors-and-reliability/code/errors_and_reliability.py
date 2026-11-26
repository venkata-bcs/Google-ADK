def retry(operation, attempts=3):
    if attempts < 1:
        raise ValueError('attempts must be positive')
    for index in range(attempts):
        try:
            return operation()
        except TimeoutError:
            if index == attempts - 1:
                raise
if __name__ == '__main__':
    calls = iter([None, 'ok'])
    def operation():
        value = next(calls)
        if value is None:
            raise TimeoutError('temporary')
        return value
    print(retry(operation))
