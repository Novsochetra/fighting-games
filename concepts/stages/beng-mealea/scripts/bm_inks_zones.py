"""The colours that change with the clock: the stone, the green and the sky of each zone. The moat is
also the crossing's; the hoist climbs from `pass` to `heap`."""
from bm_kit_matter import ramp

ZONES = ('moat', 'field', 'roof', 'pass', 'heap')

# eight steps: the joint, two of shade, two of body, three of light
STONE = dict(
    moat=ramp('#122f33', '#1d4a4c', '#2f6a6c', '#5b8790', '#98b49e', '#d0d3a0', '#f4e7a0', '#fef9d4'),
    field=ramp('#132a24', '#214538', '#3b5e41', '#64754a', '#939255', '#c4b565', '#ecd97f', '#fdf2b2'),
    roof=ramp('#172b3d', '#234665', '#3f6685', '#8a775c', '#c09152', '#e9b957', '#fddb7c', '#fff3bc'),
    **{'pass': ramp('#16222f', '#203950', '#30557c', '#48749f', '#74a0bf', '#a8cadb', '#d5e9ec', '#f6fbf2')},
    heap=ramp('#0c2830', '#103b46', '#17535b', '#287074', '#4b918b', '#82c0ae', '#bfe7d2', '#edfae8'),
)

# the odd stones of the same wall: one in four or five (`recoloured`), step for step as light
ODD_STONE = dict(
    moat=ramp('#152f30', '#2c4a41', '#526a53', '#85895f', '#b3a870', '#dac98b', '#f5e6ac', '#fffad9'),
    field=ramp('#1f2a20', '#3d412c', '#645a37', '#8f7742', '#b9964e', '#dfba62', '#f7dc8a', '#fff3bd'),
    roof=ramp('#1a2c3a', '#2f4a5a', '#5b6c6f', '#958a74', '#c4ab7b', '#e9cf95', '#fce9b9', '#fff7dd'),
    **{'pass': ramp('#14252c', '#21424a', '#366467', '#568681', '#80a896', '#b2cab0', '#dde7cc', '#f8fae6')},
    heap=ramp('#0f2636', '#193d54', '#2a5a74', '#467d93', '#739fab', '#a5c4c4', '#d3e5da', '#f3f9ea'),
)

MOSS = dict(
    moat=ramp('#16332c', '#265036', '#47703a', '#74913c', '#a9b34b', '#dcd86c', '#f8f2a8'),
    field=ramp('#14311f', '#22501f', '#437526', '#6f9a26', '#a8bd30', '#dddb48', '#f9f08e'),
    roof=ramp('#1d3536', '#3a4b35', '#646434', '#94823a', '#c6a144', '#edc95f', '#feeaa2'),
    **{'pass': ramp('#142c30', '#214746', '#38644f', '#5b855e', '#8aa672', '#bfcc94', '#ebf0c6')},
    heap=ramp('#113038', '#1f4a4b', '#3b6a55', '#668c63', '#9ab07c', '#cdd3a2', '#f1f2d3'),
)

LEAF = dict(
    moat=ramp('#10312f', '#1a5040', '#33703a', '#628f36', '#9db33f', '#d6d35a', '#f7ee9c'),
    field=ramp('#112c1d', '#1d4a25', '#3b6c25', '#6e8f22', '#aab02c', '#e2cf47', '#fdee90'),
    roof=ramp('#15323c', '#274a45', '#50643a', '#877c31', '#c49836', '#f0c14d', '#fee493'),
    **{'pass': ramp('#11302f', '#1d4d47', '#326952', '#5f8c5a', '#93ae69', '#c9d294', '#f0f2c9')},
    heap=ramp('#0c2a35', '#123f4b', '#1d5a5c', '#357566', '#659a7c', '#a2c79d', '#daeac2'),
)

# from the top of the plate (step 0) to its brightest air
SKY = dict(
    moat=ramp('#4b97ad', '#73b5b9', '#9fcdc3', '#c8dfc3', '#e8ebc2', '#faf3cc', '#fffce6'),
    field=ramp('#24482d', '#486b36', '#788f44', '#aeb258', '#ddd07a', '#f7e8a4', '#fffada'),
    roof=ramp('#3c758f', '#6fa1a5', '#bfc092', '#e9c678', '#fdcf6d', '#ffe391', '#fff5cc'),
    **{'pass': ramp('#3c6b8d', '#689bb7', '#9bc5d4', '#c9e4e5', '#eaf7ef', '#fbfff4')},
    heap=ramp('#0f3246', '#164a5d', '#22687c', '#3a8995', '#70b2ab', '#b1d8bb', '#e6f0c6'),
)
