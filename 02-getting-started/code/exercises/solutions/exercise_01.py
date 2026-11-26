import os

def configured():
    return bool(os.getenv('GOOGLE_API_KEY'))

if __name__ == '__main__':
    print(configured())
