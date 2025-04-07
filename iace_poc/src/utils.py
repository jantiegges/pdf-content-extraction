def flatten_once(input_list):
    flattened = []
    for item in input_list:
        if isinstance(item, list):
            flattened.extend(item)
        else:
            flattened.append(item)
    return flattened


def flatten_recursive(lst):
    flattened = []
    for item in lst:
        if isinstance(item, list):
            flattened.extend(flatten_recursive(item))
        else:
            flattened.append(item)
    return flattened
