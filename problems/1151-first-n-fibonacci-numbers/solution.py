def first_n_fibonacci(n):
    # Return a list of the first n Fibonacci numbers
    result =[]
    for i in range(n):
        if (i== 0) | (i== 1) : result.append(i)
        else :
            result.append (result[i-1]+ result[i-2])

    return result
