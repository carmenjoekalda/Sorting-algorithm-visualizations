import random

def bogo_sort(array):
    random.shuffle(array)
    if array == sorted(array):
        return [("done", array.copy())]
    else:
        return [("shuffle", array.copy())]