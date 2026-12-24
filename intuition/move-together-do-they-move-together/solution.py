import numpy as np
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    z_x = (xs - np.mean(xs))/np.std(xs)
    z_y = (ys - np.mean(ys))/np.std(ys)

    return np.mean(z_x*z_y)
    
        