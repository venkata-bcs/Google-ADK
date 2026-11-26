def route(message):
    message = message.lower()
    if 'refund' in message:
        return 'billing'
    if 'error' in message:
        return 'technical'
    return 'general'

if __name__ == '__main__':
    print(route('Refund please'))
