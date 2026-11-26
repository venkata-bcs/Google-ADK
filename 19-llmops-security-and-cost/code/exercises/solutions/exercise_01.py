def within_budget(tokens, limit):
    return 0 <= tokens <= limit

if __name__ == '__main__':
    print(within_budget(100,200), within_budget(300,200))
