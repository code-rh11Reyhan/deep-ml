import numpy as np
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    distances = []
    for i in range(len(known_points)):
        distances.append(((point[0] - known_points[i][0])**2 + (point[1] - known_points[i][1])**2)**(0.5))

    m = np.min(distances)
    idx = distances.index(m)

    return labels[idx]
