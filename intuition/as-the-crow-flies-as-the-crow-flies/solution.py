def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    result = 0
    for i in range(len(b)):
        result += (b[i]-a[i])**2
    return result**0.5
