import random

def bogo_sort(array):
    steps = []
    
    # Shuffle the array randomly
    random.shuffle(array)
    steps.append(("shuffle", array.copy()))
    steps.append(("done", array))
    return steps
