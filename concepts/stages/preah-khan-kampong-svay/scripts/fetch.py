import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# waits for every job of a batch on a remote ComfyUI and downloads its painting next to the local
# ones, so the rest of the workflow reads them from the same folder
COMFY = os.environ['COMFY_URL'].rstrip('/')
OUT = Path.home() / 'ComfyUI-Shared/output/preah-khan-kampong-svay'
WAIT = 20
# the RunPod proxy turns away Python's own user agent
HEADERS = {'User-Agent': 'comfy-batch/1.0'}
# a pod made by concepts/runpod/comfy_pod.py asks every request for its COMFYUI_PASSWORD
if os.environ.get('COMFY_PASSWORD'):
    HEADERS['Authorization'] = 'Bearer ' + os.environ['COMFY_PASSWORD']


def get(path, timeout):
    return urllib.request.urlopen(urllib.request.Request(f'{COMFY}{path}', headers=HEADERS), timeout=timeout)


# the proxy now and then answers 502 while the pod is busy; that round is skipped and tried again
def history():
    try:
        return json.load(get('/history?max_items=200', 60))
    except (urllib.error.URLError, TimeoutError) as error:
        print('waiting:', error, flush=True)
        return {}


def paintings(entries):
    for entry in entries.values():
        for output in entry.get('outputs', {}).values():
            for image in output.get('images', []):
                if image.get('type') == 'output' and image.get('subfolder') == 'preah-khan-kampong-svay':
                    yield image


def download(image):
    query = urllib.parse.urlencode({key: image[key] for key in ('filename', 'subfolder', 'type')})
    target = OUT / image['filename']
    target.write_bytes(get(f'/view?{query}', 120).read())
    print('got', target.name, flush=True)


def main(batch):
    names = {job['name'] for job in json.load(open(batch))}
    OUT.mkdir(parents=True, exist_ok=True)
    while names:
        for image in paintings(history()):
            name = image['filename'].rsplit('_', 2)[0]
            if name in names and '_128' not in image['filename']:
                download(image)
                names.discard(name)

        if names:
            time.sleep(WAIT)


if __name__ == '__main__':
    main(sys.argv[1])
