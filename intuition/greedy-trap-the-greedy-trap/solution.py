def best_sentence(first_chances, second_chances):
    # first_chances[i]: chance the sentence starts with word i
    # second_chances[i][j]: chance word j comes next, after word i
    # return [i, j], the most likely sentence
    best_prob = -1.0
    best_pair = [0, 0]

    for i, p1 in enumerate(first_chances):
        for j, p2 in enumerate(second_chances[i]):
            prob = p1 * p2
            if prob > best_prob:
                best_prob = prob
                best_pair = [i, j]

    return best_pair
    
