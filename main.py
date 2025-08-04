"The main.py"

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum
import uvicorn
from scale_utils import get_scale, get_scale_names
from chord_utils import get_chord, get_chord_qualities, get_diatonic_chords
from general_utils import CHROMATIC, logger

app = FastAPI()
handler = Mangum(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*']
)

@app.get('/')
async def root():
    "Just a diagnostic endpoint. If you can't hit this, dunno how to help you..."
    return {'message': 'This API sure does exist!'}

@app.get('/all_notes')
async def all_notes():
    "Returns all of the notes"
    return {'notes': CHROMATIC}

@app.get('/scale/{root_note}/{scale_name}')
async def scale_notes(root_note, scale_name):
    "Returns the notes of a scale based on the root note and scale name"
    scale = get_scale(root_note.upper(), scale_name)
    return {'scale': scale}

@app.get('/scale_names')
async def scale_names():
    "Returns the names of available scales"
    names = get_scale_names()
    return {'scales': names}

@app.get('/chord/{root_note}/{quality}')
async def chord(root_note, quality):
    "Returns a chord based on the root note and quality"
    chord_notes = get_chord(root_note.upper(), quality)
    chord_name = root_note + ' ' + quality
    chord_info = { chord_name: chord_notes}
    return {'chord': chord_info}

@app.get('/diatonic_chords/{root_note}/{scale_name}')
@app.get('/diatonic_chords/{root_note}/{scale_name}/{extensive}')
async def diatonic_chords(root_note, scale_name, extensive=None):
    """Returns a list of major or minor chords diatonic to a scale.
    Setting complex returns all chord qualities diatonic to a scale"""
    chord_list = get_diatonic_chords(root_note.upper(), scale_name, extensive)
    return {'chords': chord_list}

@app.get('/chord_qualities')
async def chord_qualities():
    "Returns a list of available chord qualities"
    qualities = get_chord_qualities()
    return {'chord_qualities': qualities}

if __name__ == '__main__':
    logger.info('Initializing...')
    uvicorn.run('main:app', host='0.0.0.0', port=8012, reload=True)
