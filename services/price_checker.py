def is_price_dropped(current, previous, threshold):
    if current is None or previous is None:
        return False
    return (previous - current) >= threshold
