def rearrange_list(input_list):
    non_negative = [x for x in input_list if x >= 0]
    negative = [x for x in input_list if x < 0]
    return non_negative + negative


print(rearrange_list([3, -2, 0, -5, 7, -1, 4]))

