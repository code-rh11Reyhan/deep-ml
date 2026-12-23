import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    m = np.sum(values)/len(values)

    return np.sqrt(np.mean(np.abs(values - m)**2))

