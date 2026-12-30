"""Minimal stdlib PDF text extractor (FlateDecode content streams, Tj/TJ strings).
Usage: python3 -I pdftext.py file.pdf > out.txt   (math will be garbled; text mostly readable)"""
import sys, re, zlib
data = open(sys.argv[1], 'rb').read()
out = []
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    raw = data[start:end]
    try:
        dec = zlib.decompress(raw)
    except Exception:
        try:
            dec = zlib.decompressobj().decompress(raw)
        except Exception:
            continue
    if b'TJ' not in dec and b'Tj' not in dec:
        continue
    page = []
    for tm in re.finditer(rb'\[(.*?)\]\s*TJ|\((.*?)(?<!\\)\)\s*Tj|(T\*|Td|TD|\')', dec, re.S):
        if tm.group(1) is not None:
            parts = re.findall(rb'\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)', tm.group(1))
            s = b''
            for p, num in parts:
                if p:
                    s += p
                elif num and float(num) < -200:
                    s += b' '
            page.append(s)
        elif tm.group(2) is not None:
            page.append(tm.group(2))
        else:
            page.append(b'\n')
    txt = b''.join(page)
    txt = re.sub(rb'\\([()\\])', rb'\1', txt)
    out.append(txt.decode('latin-1'))
sys.stdout.write('\n=====\n'.join(out))
