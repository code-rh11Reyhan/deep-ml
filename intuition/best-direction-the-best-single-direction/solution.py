import numpy as np
def main_direction(points):
    # points: [x, y] for each town
    # return the road's direction [dx, dy], length 1, that keeps
    # the towns most spread out once each moves onto the road
    # (either sign is fine)
    centered = points - np.mean(points, axis = 0);
    _, _, vt = np.linalg.svd(centered);

    return vt[0];
