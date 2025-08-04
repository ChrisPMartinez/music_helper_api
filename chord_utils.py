"Calculates and returns different chords"
from general_utils import logger, CHROMATIC
from scale_utils import get_scale

chords = {
    'maj': [0, 4, 7],
    'maj6': [0, 4, 7, 9],
    'dom7': [0, 4, 7, 10],
    'maj7': [0, 4, 7, 11],
    'aug': [0, 4, 8],
    'aug7': [0, 4, 8, 10],
    'sus4': [0, 5, 7],
    'sus2': [0, 2, 7],
    'min': [0, 3, 7],
    'min6': [0, 3, 7, 9],
    'min7': [0, 3, 7, 10],
    'minmaj7': [0, 3, 7, 11],
    'dim': [0, 3, 6],
    'dim7': [0, 3, 6, 9],
}

def check_chord_diatonic(chord_notes, scale):
    "Checks if a chord is diatonic to a scale"
    if set(chord_notes).issubset(scale):
        return True
    return False

def get_chord(root, quality):
    "Returns a chord based on the root note and quality"
    start = CHROMATIC.index(root)

    if start is None:
        logger.error('Invalid Root Note: %s', root)
        return None

    intervals = chords[quality]

    if intervals is None:
        logger.error('Invalid Chord Quality %s', quality)
        return None

    chord = []

    root_chromatic = CHROMATIC[start:] + CHROMATIC[:start]

    for interval in intervals:
        chord.append(root_chromatic[interval])

    return chord

def get_diatonic_chords(root, scale, extensive=None):
    """Returns all major or minor chords diatonic to a scale.
    Setting extensive returns all chord qualities diatonic to a scale"""

    scale = get_scale(root, scale)
    diatonic_chords = []

    for note in scale:
        if extensive:
            for quality in chords:
                chord_notes = get_chord(note, quality)
                if check_chord_diatonic(chord_notes, scale):
                    chord_name = note + ' ' + quality
                    chord = { 'chord_name': chord_name, 'chord_notes': chord_notes }
                    diatonic_chords.append(chord)
        else:
            chord_notes = get_chord(note, 'maj')
            chord_name = note + ' maj'
            if check_chord_diatonic(chord_notes, scale):
                chord = {'chord_name': chord_name, 'chord_notes': chord_notes}
                diatonic_chords.append(chord)

            chord_notes = get_chord(note, 'min')
            chord_name = note + ' min'
            if check_chord_diatonic(chord_notes, scale):
                chord = {'chord_name': chord_name, 'chord_notes': chord_notes}
                diatonic_chords.append(chord)


    return diatonic_chords

def get_chord_qualities():
    "Returns the qualities of all the chords available"
    chord_qualities = []
    for quality in chords:
        chord_qualities.append(quality)
    return chord_qualities
