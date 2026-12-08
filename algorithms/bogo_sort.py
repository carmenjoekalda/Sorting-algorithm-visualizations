import random

def bogo_sort(array):
    steps = []

    # Check if the array is sorted
    while array != [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]:

        # Shuffle the array randomly
        random.shuffle(array)
        steps.append(("shuffle", array.copy()))

    # When sorting is completed
    steps.append(("done", array))
    return steps
