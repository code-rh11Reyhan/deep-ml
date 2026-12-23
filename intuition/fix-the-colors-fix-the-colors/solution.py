import numpy as np
def fix(photo):
    # photo: the camera's photo, a numpy array of shape (13, 16, 3): each pixel's red, green and blue, from 0 to 255
    # photo[y, x] is one pixel, photo[:, :, 0] all the reds
    # return the photo with the light's colour taken out, as bright as it was, the same shape
    blue_avg = np.mean(photo[:, :, 2])
    red_avg = np.mean(photo[:, :, 0])
    green_avg = np.mean(photo[:, :, 1])

    gray_ref = (red_avg + blue_avg + green_avg)/3
    if red_avg>0:
        photo[:,:,0] *= gray_ref/red_avg
    if green_avg>0:
        photo[:,:,1] *= gray_ref/green_avg
    if blue_avg>0:
        photo[:,:,2] *= gray_ref/blue_avg

    return photo


    
