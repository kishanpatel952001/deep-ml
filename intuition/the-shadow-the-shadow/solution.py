def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    v_sq = (sum([i*i for i in direction]))**0.5
    a_dot_v = sum([i*j for i,j in zip(arrow,direction)])

    return a_dot_v/v_sq
