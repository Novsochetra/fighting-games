import json

import mlx.core as mx
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

MODEL = 'mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit'
VOICE = (
    'A mature British male documentary narrator in his sixties. Deep, warm, resonant baritone voice. '
    'Speaks slowly and calmly with quiet wonder and gravitas, with long thoughtful pauses, close to '
    'the microphone, like the narration of a cinematic nature film.'
)
TAKE = 2

# the model makes up a new voice each time it is asked, so every line is said in one take
lines = json.load(open('lines.json'))
mx.random.seed(TAKE)
spoken = list(
    load_model(MODEL).generate_voice_design(
        text='\n\n'.join(lines.values()), language='English', instruct=VOICE, max_tokens=4096
    )
)
sound = np.concatenate([np.array(part.audio).reshape(-1) for part in spoken])
sf.write('take.wav', sound, spoken[0].sample_rate)
