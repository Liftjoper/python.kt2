def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""

    digits = [str(d) for d in lst]

    area = ''.join(digits[:3])
    middle = ''.join(digits[3:6])
    last = ''.join(digits[6:])
    return f"({area}) {middle}-{last}"



def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    
    lower_text = [c.lower() for c in text]
    counts = {}
    for c in lower_text:
        counts[c] = counts.get(c, 0) + 1
    result = []
    for c in text:
        if counts[c.lower()] == 1:
            result.append('(')
        else:
            result.append(')')
    return ''.join(result)



def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3 без словарей"""
    if len(walk) != 10:
        return False
    n = 0
    s = 0
    w = 0
    e = 0
    for direction in walk:
        if direction == "n":
            n += 1
        elif direction == "s":
            s += 1
        elif direction == "w":
            w += 1
        elif direction == "e":
            e += 1
    return n == s and w == e




def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""

    non_zeros = [x for x in lst if x != 0]
    zeros = [0 for x in lst if x == 0]
    return non_zeros + zeros



def find_uniq(lst: list) -> float:
    """Решение для Задачи 5"""

    counts = {}
    for num in lst:
        counts[num] = counts.get(num, 0) + 1

    for num in lst:
        if counts[num] == 1:
            return num
    return None
