def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    num = sum(x * y for x, y in zip(xs, ys))
    den = sum(x ** 2 for x in xs)
    return num / den if den != 0 else 0
