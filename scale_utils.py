"Calculates and returns different scales"
from general_utils import logger, CHROMATIC


scales = {
    'chromatic': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'major': [0, 2, 4, 5, 7, 9, 11],
    'minor': [0, 2, 3, 5, 7, 8, 10],
    'harmonic_minor': [0, 2, 3, 5, 7, 8, 11],
    'major_pentatonic': [0, 2, 4, 7, 9],
    'minor_pentatonic': [0, 3, 5, 7, 10],
    'ionian': [0, 2, 4, 5, 7, 9, 11],
    'dorian': [0, 2, 3, 5, 7, 9, 10],
    'phrygian': [0, 1, 3, 5, 7, 8, 10],
    'lydian': [0, 2, 4, 6, 7, 9, 11],
    'mixolydian': [0, 2, 4, 5, 7, 9, 10],
    'aeolian': [0, 2, 3, 5, 7, 8, 10],
    'locrian': [0, 1, 3, 5, 6, 8, 10],
}

def get_scale(root, scale_name):
    "Returns the notes of a scale based on the root note"

    start = CHROMATIC.index(root)

    if start is None:
        logger.error('Invalid Root Note: %s', root)
        return None

    intervals = scales[scale_name]

    if intervals is None:
        logger.error('Invalid Scale Name %s', scale_name)
        return None

    scale = []

    root_chromatic = CHROMATIC[start:] + CHROMATIC[:start]

    for interval in intervals:
        scale.append(root_chromatic[interval])

    return scale

def get_scale_names():
    "Returns the names of all the scales available"
    names = []
    for name in scales:
        names.append(name)
    return names
