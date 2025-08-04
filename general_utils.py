"General utilities that might be used throughout the application"
import logging
from uvicorn.config import LOGGING_CONFIG

LOGGING_CONFIG['formatters']['default']['fmt'] = '%(asctime)s %(levelprefix)s %(message)s'

logger = logging.getLogger('uvicorn')

CHROMATIC = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# TODO - come up with a way to handle sharps / flats as appropriate for the scale / chord
