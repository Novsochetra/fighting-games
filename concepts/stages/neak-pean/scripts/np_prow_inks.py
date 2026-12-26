"""The Prow Bearer's forty colours, in the order his sheet holds them: the painter's own, brought together
from every pose by np_fit.palette_of. They stay as they are, so that a pose painted again joins the others.
"""
import numpy as np

INKS = np.array([
    [int(ink[at:at + 2], 16) for at in (0, 2, 4)]
    for ink in """
    fcd6aa fbc68d fbbc7d f9ae71 f19961 d59e77 e78454 c18b6b d9883d b18368
    c7804f d97148 ee494b a8745a bb7344 c45e3b 966752 ac5c38 59736b 835949
    c52b32 4d6b64 a0452f 555b58 85432f 694c41 8d2827 52403a 68372d 6b2020
    522d28 3b3131 382626 4a1b1b 341719 251d1e 270c14 1a1014 12050f 03010a
    """.split()
])
