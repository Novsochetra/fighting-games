"""A piece before the eye on the old canal, darkened toward a silhouette."""
import numpy as np
from PIL import Image


def shaded(picture, share):
    dark = np.array(picture.convert('RGBA')).astype(float)
    dark[..., :3] *= (share, share + 0.04, share)

    return Image.fromarray(dark.astype(np.uint8))
