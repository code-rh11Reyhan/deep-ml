import numpy as np
def edge(patch):
    # patch: 3x3 brightnesses (a numpy array), the pixel in the middle
    # patch[1][1] is the pixel, patch[0] the row above, patch[:, 0] the column to its left
    # return how strong the edge is at the pixel: how fast the brightness changes, per pixel
    
    gx = (patch[:, 2].mean() - patch[:, 0].mean())/2
    gy = (patch[2, :].mean() - patch[0, :].mean())/2

    return np.hypot(gx, gy)
    