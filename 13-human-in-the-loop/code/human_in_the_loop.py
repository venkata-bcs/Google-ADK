def apply_order(order_id: str, approved: bool) -> dict:
    """Simulated application boundary; approval is supplied by trusted UI."""
    if approved is not True:
        return {'status':'rejected'}
    return {'status':'simulated', 'order_id':order_id}
if __name__ == '__main__':
    print(apply_order('A1', False))
    print(apply_order('A1', True))
