"""Where each of her painted heads lies in the picture: the outline of its face and of its cap of
hair, the middle of her face, the point she is hung by, the plain columns and rows drawn `twice`, as the painter
drew the heads in profile a little smaller, where the `flower` lies from the middle of her face, an even number
of columns and an odd one of rows, and the `crown` drawn anew where he pressed the skull flat (bm_ap_crowns), its
strands by `dome` (bm_ap_dome), which leaves out what lies past her parting where the head `is_open` there."""
from bm_ap_crowns import SWEEP
from bm_ap_dome import CROSSING, STRAYS, THROWN_BACK, UPRIGHT
from bm_ap_faces_tipped import SEVEN_EIGHTHS
from bm_ap_heads_redrawn import CALM_EYES, DRIFTING_EYE, SIDE_CHIN, SWEEP_CHIN
from bm_ap_round import CALM, DRIFT, SIDE, TURNED
from bm_ap_steep import STEEP

HEADS = {
    # three quarters, upright
    'calm': dict(
        middle=(75, 48),
        redrawn=CALM_EYES,
        top=CALM,
        flower=(-16, -17),
        face=[(78, 24), (81, 26), (85, 31), (86, 34), (86, 50), (85, 56), (84, 58), (81, 62), (80, 65), (72, 65), (67, 61),
              (64, 59), (64, 40), (66, 39), (70, 37), (76, 25)],
        cap=[(60, 14), (73, 14), (84, 20), (90, 29), (91, 34), (91, 44), (86, 46), (85, 31), (78, 24), (72, 37), (66, 40), (64, 48),
             (59, 44), (56, 49), (52, 43), (49, 47), (44, 42), (44, 33), (48, 24)],
    ),
    # the same as her hair floats: only the crown of the cap is left, so the locks bend out from under it
    'lifted': dict(
        middle=(75, 48),
        like='calm',
        fades=46,
        cap=[(60, 14), (73, 14), (84, 20), (90, 29), (91, 34), (91, 44), (86, 46), (85, 31), (78, 24), (72, 37), (66, 40), (64, 48),
             (61, 42), (59, 34), (56, 31), (53, 32), (50, 29), (46, 29), (48, 24)],
    ),
    # from the front, drawn by hand (bm_ap_front)
    'front': dict(middle=(0, 0)),
    # three quarters, tipped forward
    'drift': dict(
        middle=(211, 53),
        redrawn=DRIFTING_EYE,
        top=DRIFT,
        flower=(-18, -17),
        face=[(217, 31), (219, 33), (222, 38), (223, 44), (223, 56), (221, 61), (218, 65), (215, 70), (212, 72), (207, 71),
              (201, 67), (198, 63), (198, 50), (201, 46), (209, 43), (215, 36)],
        cap=[(196, 18), (211, 18), (222, 24), (227, 34), (227, 48), (223, 49), (222, 38), (217, 31), (210, 43), (202, 47), (198, 56),
             (194, 48), (190, 54), (186, 46), (182, 50), (179, 42), (177, 44), (179, 34), (184, 26)],
    ),
    # on her way from the one to the other: the far cheek and eye going out of sight
    'turned': dict(
        middle=(211, 53),
        like='drift',
        redrawn=SEVEN_EIGHTHS,
        top=TURNED,
    ),
    # in profile, diving
    'dive': dict(
        middle=(348, 76),
        flower=(-12, -19),
        fades=324,
        twice=((340, 351), (54, 65, 77, 88)),
        face=[(355, 57), (357, 58), (359, 62), (359, 70), (357, 74), (358, 78), (360, 80), (360, 82), (357, 83), (357, 86),
              (354, 89), (352, 93), (349, 93), (344, 90), (338, 83), (338, 79), (343, 72), (348, 67), (353, 60)],
        cap=[(332, 41), (345, 43), (354, 49), (360, 58), (361, 66), (358, 72), (357, 58), (348, 67), (340, 76), (336, 74),
             (338, 66), (330, 64), (326, 58), (330, 52), (324, 46)],
    ),
    # the same where she falls the steepest
    'steep': dict(
        middle=(348, 76),
        like='dive',
        crown=STEEP,
        flower=(-8, -21),
    ),
    # in profile, her hair behind her
    'side': dict(
        middle=(82, 176),
        redrawn=SIDE_CHIN,
        top=SIDE,
        flower=(-16, -17),
        fades=51,
        twice=((66, 79, 58), (147, 155, 166, 177, 190)),
        face=[(84, 157), (87, 159), (89, 163), (89, 176), (91, 178), (93, 180), (93, 181), (90, 183), (90, 187), (88, 190),
              (88, 194), (83, 194), (78, 191), (75, 189), (75, 176), (76, 171), (81, 165), (83, 160)],
        cap=[(56, 144), (68, 145), (82, 150), (89, 158), (90, 174), (89, 163), (84, 157), (76, 171), (74, 180), (70, 172),
             (66, 178), (62, 168), (56, 164), (50, 160), (54, 152)],
    ),
    # in profile, her hair before her
    'sweep': dict(
        middle=(162, 176),
        redrawn=SWEEP_CHIN,
        flower=(-16, -17),
        crown=SWEEP,
        dome=UPRIGHT,
        twice=((140, 151, 159), (151, 166, 177, 191)),
        face=[(165, 158), (167, 160), (169, 163), (169, 175), (172, 178), (173, 180), (173, 182), (171, 183), (171, 188),
              (169, 191), (169, 194), (163, 194), (157, 191), (155, 188), (155, 173), (158, 169), (162, 165), (164, 160)],
        cap=[(145, 148), (158, 148), (166, 151), (170, 157), (166, 158), (155, 173), (154, 184), (150, 176), (147, 182),
             (142, 174), (138, 180), (134, 172), (128, 176), (128, 168), (134, 156)],
    ),
    # the same as the hair of her far side is thrown forward out of her parting
    'swept': dict(
        middle=(162, 176),
        like='sweep',
        is_open=True,
    ),
    # in profile, thrown back
    'back': dict(
        middle=(314, 172),
        dome=THROWN_BACK,
        flower=(-22, -11),
        strays=STRAYS,
        twice=((299, 311, 321), (158, 177)),
        face=[(303, 154), (308, 155), (314, 157), (317, 161), (318, 163), (324, 163), (325, 167), (326, 170), (327, 173),
              (330, 176), (330, 179), (324, 182), (316, 184), (311, 182), (307, 176), (306, 168), (306, 160), (304, 156)],
        cap=[(287, 156), (291, 153), (297, 151), (305, 150), (316, 156), (318, 160), (308, 154), (303, 154), (306, 176), (303, 180), (299, 174),
             (295, 178), (290, 172), (286, 176), (280, 170), (281, 160)],
    ),
    # the same as a blow throws all the hair over her brow up but for two strands
    'struck': dict(
        middle=(314, 172),
        like='back',
        strays=CROSSING,
    ),
}


def spec_of(name):
    """What a head is cut by; one that is `like` another is that one, redrawn."""
    spec = HEADS[name]

    return {**HEADS[spec['like']], **spec} if 'like' in spec else spec
