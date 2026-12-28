from scipy.spatial import distance as dist


def eye_aspect_ratio(eye):
    """Calculate the eye aspect ratio from six ordered eye landmarks.

    The landmarks should follow the conventional six-point eye contour:
    left corner, upper-left, upper-right, right corner, lower-right,
    lower-left. A zero horizontal eye width is rejected because the ratio
    would otherwise be undefined.
    """
    if len(eye) != 6:
        raise ValueError('eye must contain exactly six landmarks')

    vertical_a = dist.euclidean(eye[1], eye[5])
    vertical_b = dist.euclidean(eye[2], eye[4])
    horizontal = dist.euclidean(eye[0], eye[3])

    if horizontal == 0:
        raise ValueError('eye landmarks must have non-zero horizontal width')

    return (vertical_a + vertical_b) / (2.0 * horizontal)
