def calculate_brightness(img):
    
    # Check if image is empty
    if not img or not img[0]:
        return -1

    row_length = len(img[0])
    brightness = 0
    total_pixels = 0

    for row in img:
        # Check inconsistent row length
        if len(row) != row_length:
            return -1

        for pixel in row:
            # Check invalid pixel values
            if not isinstance(pixel, (int, float)) or pixel < 0 or pixel > 255:
                return -1

            brightness += pixel
            total_pixels += 1

    average = brightness / total_pixels
    return round(average, 2)