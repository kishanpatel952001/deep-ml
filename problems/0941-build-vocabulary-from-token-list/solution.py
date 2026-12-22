def build_vocab(tokens):
    """
    Build a vocabulary dictionary from a list of tokens.

    Args:
        tokens: list of string tokens

    Returns:
        Dict mapping each unique token (sorted) to a unique integer ID starting from 0.
    """
    gen = dict()
    se = sorted(set(tokens))
    gen = {i:n for n,i in enumerate(se)}

    return {i:gen[i] for i in sorted(tokens)}
