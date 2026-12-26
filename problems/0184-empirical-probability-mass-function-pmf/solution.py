def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    samples = list(samples)
    if len(samples) == 0:
        return samples
    
    freq = {}
    ans = []
    for i in samples:
        freq[i] = freq.get(i, 0) + 1;
    sum = 0;
    for i in freq.values():
        sum += i;
    
    for i in sorted(freq.keys()):
        tup = (i, freq[i]/sum)
        ans.append(tup);

    return ans;
