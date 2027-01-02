"""pixelize_call.py <tool> '<json>': one call to Pixelize's own agent tools; the pictures it answers with go to a temporary folder."""
import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

PIXELIZE_MCP = Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize/.venv/bin/pixelize-mcp'
AGENT = 'Tonle Sap'


def save_picture(content, folder, place):
    path = Path(folder) / f'picture-{place}.png'
    path.write_bytes(base64.b64decode(content['data']))

    return str(path)


def call(tool, **given):
    ask = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
           'params': {'name': tool, 'arguments': {'agent': AGENT, **given}}}
    out = subprocess.run([PIXELIZE_MCP], input=json.dumps(ask) + '\n', capture_output=True, text=True,
                         env={**os.environ, 'PIXELIZE_AGENT': AGENT})
    answer = json.loads(out.stdout.splitlines()[-1])
    if 'error' in answer:
        return f"ERROR {answer['error']}", []

    result = answer['result']
    text = '\n'.join(part['text'] for part in result['content'] if part['type'] == 'text')
    images = [part for part in result['content'] if part['type'] == 'image']
    folder = tempfile.mkdtemp() if images else None
    pictures = [save_picture(part, folder, i) for i, part in enumerate(images)]

    return ('FAILED ' if result.get('isError') else '') + text, pictures


if __name__ == '__main__':
    said, saved = call(sys.argv[1], **json.loads(sys.argv[2] if len(sys.argv) > 2 else '{}'))
    print(said[:6000])
    print(saved)
