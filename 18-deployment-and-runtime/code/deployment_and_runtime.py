import os

def configuration():
    return {'host':'127.0.0.1', 'port':int(os.getenv('PORT','8000'))}
if __name__ == '__main__':
    print(configuration())
