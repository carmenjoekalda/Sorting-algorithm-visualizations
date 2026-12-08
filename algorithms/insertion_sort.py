def insertion_sort(array):
    steps = []

    # Look through all elements starting from the second element
    for i in range(1, len(array)):
        key = array[i]
        j = i - 1

        # Compare the current element with elements before it
        while j >= 0:
            steps.append(("compare", j, i, array.copy()))

            if array[j] > key:
                # Move the larger element one position to the right
                array[j + 1] = array[j]
                steps.append(("swap", j, j + 1, array.copy()))
                j -= 1
            else:
                break

        # Insert the current element into its correct position
        array[j + 1] = key
        steps.append(("swap", i, j + 1, array.copy()))

    # When sorting is completed
    steps.append(("done", array))
    return steps
