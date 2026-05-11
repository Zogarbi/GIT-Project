def remove_duplicates(input_list):
    result = []
    seen = set()
    for item in input_list:
        key = (type(item), item)
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result

print(remove_duplicates([1, 1.0, '1', -1, 1]))  # [1, 1.0, '1', -1]
