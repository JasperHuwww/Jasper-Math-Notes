import re, sys, zlib
data = open(sys.argv[1], 'rb').read()
out = []
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    if end < 0: continue
    chunk = data[start:end]
    try:
        dec = zlib.decompress(chunk)
    except Exception:
        try:
            dec = zlib.decompressobj().decompress(chunk)
        except Exception:
            continue
    if b'BT' not in dec: continue
    txt = []
    for bt in re.findall(rb'BT(.*?)ET', dec, re.S):
        line = []
        for tok in re.finditer(rb'\[(.*?)\]\s*TJ|\((.*?)(?<!\\)\)\s*Tj|(T\*|Td|TD)', bt, re.S):
            if tok.group(1) is not None:
                parts = re.findall(rb'\((.*?)(?<!\\)\)|(-?\d+\.?\d*)', tok.group(1), re.S)
                s = b''
                for p, n in parts:
                    if p: s += p
                    elif n and float(n) < -200: s += b' '
                line.append(s)
            elif tok.group(2) is not None:
                line.append(tok.group(2))
            else:
                line.append(b' ')
        txt.append(b''.join(line))
    out.append(b' '.join(txt))
s = b'\n'.join(out)
s = s.replace(b'\\(', b'(').replace(b'\\)', b')')
sys.stdout.write(s.decode('latin-1'))
