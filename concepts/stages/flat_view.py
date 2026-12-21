"""The strict view words of missions 20 to 27: every solid thing is drawn flat from the side.

"Straight side view" alone lets the painter turn a crate, a cart or a raft a little, so its top and
a second side show, and it no longer sits with the flat tiles. The tile sheets also say
"flat with no perspective", so these say it too. Each make_batch.py passes its prompts through here.
"""
import re

FLAT = 'flat with no perspective'
NO_TOPS = f'{FLAT}, only the front faces are visible and the top surfaces are not visible'

STRICT = re.compile(
    r'no perspective|edge-on|flat profile|side profile|(top|tops|surfaces?) (are |is )?not visible|'
    r'no (floor |deck |top )?surfaces? (visible|seen)|(not|nothing) seen from above|no view from above'
)
VIEW = re.compile(r'straight (side|front) view(?! from ground level)( at eye level)?')

# bodies turn a little to the camera like every fighter in the game, the doors are three-quarter on
# purpose (the heroes run into them), and what is far, dark, water or light has no top to show
NOT_A_THING = re.compile(
    r'-(sky|card|mock|fx|life|loot|door|boss|elephant|ox-trot|balaha|guard|shield-kneel|rescued|water|'
    r'moat-surface|stream|deep-roost)\b|-(far|front|paddy|canopy|hang|eaves)(-b)?$'
)
BODY = re.compile(r'game (character|creature) sprite')
# a building's roof slopes toward the camera: told that no top shows, the painter may leave the roof out
WHOLE_BUILDING = re.compile(r'layer,|background set piece|side-scrolling game set piece|pixel art game set piece sprite,')
# but what is walked on must be one level line, or the heroes seem to stand behind it
WALKED = re.compile(r'-(tower-bridge|trunk-bridge|root-bridge|bridge-stage|arena-gantry)\b')


def is_weak(name, text):
    if NOT_A_THING.search(name) or BODY.search(text):
        return False

    return not STRICT.search(text)


def flat_view(name, text):
    if not is_weak(name, text):
        return text

    words = FLAT if WHOLE_BUILDING.search(text[:200]) and not WALKED.search(name) else NO_TOPS

    return VIEW.sub(lambda view: f'straight {view[1]} view at eye level, {words}', text, count=1)
