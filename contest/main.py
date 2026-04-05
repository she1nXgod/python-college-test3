def array_diff(a: list, b: list) -> list:
    """Решение для Задачи 1"""
    res = []
    for x in a:
        if x not in b:
            res.append(x)
    return res


def sum_pairs(nums: list, sum: int) -> list:
    """Решение для Задачи 2"""
    seen = set()
    for num in nums:
        need = sum - num
        if need in seen:
            return [need, num]
        seen.add(num)
    return None


def remove_duplicate_ids(obj: dict) -> dict:
    """Решение для Задачи 3"""
    seen = set()
    res = {}
    keys = list(obj.keys())
    int_keys = []
    for k in keys:
        int_keys.append(int(k))
    int_keys.sort(reverse=True)
    for ik in int_keys:
        k = str(ik)
        temp = []
        for char in obj[k]:
            if char not in seen:
                temp.append(char)
                seen.add(char)
        res[k] = temp
    final = {}
    final_keys = []
    for k in res.keys():
        final_keys.append(int(k))
    final_keys.sort()
    for fk in final_keys:
        final[str(fk)] = res[str(fk)]
    return final


def lazy(n):
    """Решение для Задачи 4"""
    def decorator(func):
        func.cnt = 0
        def wrapper(*args):
            func.cnt = func.cnt + 1
            if n > 0:
                if func.cnt == 1:
                    return func(*args)
                if (func.cnt - 1) % n == 0:
                    return func(*args)
                else:
                    return None
            else:
                if n == -1:
                    return None
                m = -n
                if func.cnt % m == 0:
                    return None
                else:
                    return func(*args)
        return wrapper
    return decorator