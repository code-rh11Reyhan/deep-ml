def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    mean = 0;
    for i in class_scores:
        mean += i/len(class_scores);
    
    std = 0;
    for i in class_scores:
        std += ((i - mean)**2)/len(class_scores);
    
    std = std**(0.5);
    

    return (score - mean)/std;