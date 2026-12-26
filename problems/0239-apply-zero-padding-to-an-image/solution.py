import numpy as np

def zero_pad_image(img, pad_width):
    """
    Add zero padding around a grayscale image.
    
    Args:
        img: 2D list or numpy array of pixel values
        pad_width: integer number of pixels to pad on each side
    
    Returns:
        Padded image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here
    arr_img = np.asarray(img);

    if arr_img.ndim !=2:
        return -1;

    if len(img) == 0 or len(img[0]) == 3 or pad_width<0 :
        return -1;
    
    p = pad_width

    arr = []
    new_width = len(img[0]) + 2*p ;

    for i in range(p):
        arr.append([0]*new_width)

    for row in img:
        arr.append([0]*p + [val for val in row] + [0]*p)

    for i in range(p):
        arr.append([0]*new_width)

    return arr;
    