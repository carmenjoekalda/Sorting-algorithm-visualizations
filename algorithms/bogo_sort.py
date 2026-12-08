import random

def bogo_sort(array):
    steps = []

    # Check if the array is sorted
    while array != sorted(array):

        # Shuffle the array randomly
        random.shuffle(array)
        steps.append(("shuffle", array.copy()))

    # When sorting is completed
    steps.append(("done", array))
    return steps
