def estimate(input_tokens, output_tokens, input_rate, output_rate):
    """Rates are hypothetical currency units per million tokens."""
    if min(input_tokens, output_tokens, input_rate, output_rate) < 0:
        raise ValueError('negative input')
    return (input_tokens*input_rate + output_tokens*output_rate)/1_000_000
if __name__ == '__main__':
    print(f'{estimate(1000,500,1,2):.4f}')
