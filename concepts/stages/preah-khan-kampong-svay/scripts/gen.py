import copy
import json
import os
import sys
import urllib.request

HERE = sys.argv[0].rsplit('/', 1)[0]
# the local Comfy Desktop, or a ComfyUI on a rented GPU (COMFY_URL=https://<pod>-8188.proxy.runpod.net)
COMFY = os.environ.get('COMFY_URL', 'http://127.0.0.1:8188').rstrip('/')
# the RunPod proxy turns away Python's own user agent
HEADERS = {'Content-Type': 'application/json', 'User-Agent': 'comfy-batch/1.0'}
# a pod made by concepts/runpod/comfy_pod.py asks every request for its COMFYUI_PASSWORD
if os.environ.get('COMFY_PASSWORD'):
    HEADERS['Authorization'] = 'Bearer ' + os.environ['COMFY_PASSWORD']

STYLE = '16-bit retro arcade beat em up art, limited color palette, crisp hard-edged pixels, no anti-aliasing'
MAGENTA = 'on a flat solid magenta #FF00FF background, evenly spaced, not touching, no shadows on the background'


def build(job):
    graph = copy.deepcopy(json.load(open(f'{HERE}/template.json')))

    for node in ('51', '52', '53', '54', '55'):
        graph.pop(node, None)

    # the prompt helper is off, and a ComfyUI without its node refuses the whole graph
    for node in ('30:16', '30:17', '30:18'):
        graph.pop(node, None)

    graph['30:21']['inputs']['on_true'] = ['30:19', 0]

    text = job['text'] + (', ' + MAGENTA if job.get('magenta') else '') + ', ' + STYLE
    graph['30:19']['inputs']['value'] = text
    graph['30:3']['inputs']['seed'] = job['seed']
    graph['49']['inputs']['aspect_ratio'] = job['ratio']
    graph['29']['inputs']['filename_prefix'] = 'preah-khan-kampong-svay/' + job['name']

    if job.get('init'):
        graph['i1'] = {'class_type': 'LoadImage', 'inputs': {'image': job['init']}}
        graph['i2'] = {'class_type': 'VAEEncode', 'inputs': {'pixels': ['i1', 0], 'vae': ['30:12', 0]}}
        graph['30:3']['inputs']['latent_image'] = ['i2', 0]
        graph['30:3']['inputs']['denoise'] = job['denoise']

    return graph


def queue(job):
    body = json.dumps({'prompt': build(job)}).encode()
    request = urllib.request.Request(f'{COMFY}/prompt', body, HEADERS)
    answer = json.load(urllib.request.urlopen(request))
    print(job['name'], answer.get('prompt_id'), answer.get('node_errors'))


for job in json.load(open(sys.argv[1])):
    queue(job)
