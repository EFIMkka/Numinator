def generate_list_for_game(user_num: int) -> list[int]:
    list_len = 10 ** len(str(user_num)) + 1
    nums = [i for i in range(1, list_len)]

    return nums