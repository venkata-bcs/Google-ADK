def retrieve(query, docs):
    return [key for key, text in docs.items() if query.lower() in text.lower()]

if __name__ == '__main__':
    print(retrieve('tea', {'a':'Tea costs 20', 'b':'Coffee costs 30'}))
