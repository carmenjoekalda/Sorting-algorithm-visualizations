def shell_sort(array):
    steps = []
    n = len(array)

    # Start with a gap of half the array length
    gap = n // 2
    while gap > 0:

        # Look through elements separated by the gap
        for i in range(gap, n):
            temp = array[i]
            j = i

            # Compare elements that are separated by the gap
            while j >= gap:
                steps.append(("compare", j - gap, j, array.copy()))
                if array[j - gap] > temp:
                    array[j] = array[j - gap]
                    j -= gap
                else:
                    steps.append(("no_swap", j - gap, j, array.copy()))
                    break

            # Insert the element into its correct position
            array[j] = temp
            if j != i:
                steps.append(("swap", i, j, array.copy()))
                steps.append(("no_swap", i, j, array.copy()))

        # Reduce the gap
        gap //= 2

    # When sorting is completed
    steps.append(("done", array))
    return steps
