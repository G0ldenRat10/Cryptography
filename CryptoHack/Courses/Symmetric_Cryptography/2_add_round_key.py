state = [
    [206, 243, 61, 34],
    [171, 11, 93, 31],
    [16, 200, 91, 108],
    [150, 3, 194, 51],
]

round_key = [
    [173, 129, 68, 82],
    [223, 100, 38, 109],
    [32, 189, 53, 8],
    [253, 48, 187, 78],
]


def add_round_key(s, k):
    state_array = []
    round_key_array = []
    flag_bytes_array = []
    for row in s:
        for value in row:
            state_array.append(value)
    for row in k:
        for value in row:
            round_key_array.append(value)
    for i in range(len(state_array)):
        value = state_array[i] ^ round_key_array[i]
        flag_bytes_array.append(value)
    return(bytes(flag_bytes_array))



print(add_round_key(state, round_key))

