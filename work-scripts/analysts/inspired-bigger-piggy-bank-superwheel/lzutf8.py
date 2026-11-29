# Decode Inspired's {"t":2,"d":<base64 of LZ-UTF8>} manifests. Reads a file path, prints/returns JSON text.
import base64, json, sys
def lzutf8(b):
    out = bytearray(); i = 0; n = len(b)
    while i < n:
        c = b[i]
        if c >> 6 != 3 or i + 1 >= n or b[i+1] >> 7 == 1:
            out.append(c); i += 1; continue
        if c >> 5 == 6:
            ln = c & 31; dist = b[i+1]; i += 2
        else:
            ln = c & 31; dist = (b[i+1] << 8) | b[i+2]; i += 3
        st = len(out) - dist
        for k in range(ln): out.append(out[st + k])
    return bytes(out)
def load(path):
    d = json.load(open(path))
    if isinstance(d, dict) and set(d) == {'t', 'd'}:
        return json.loads(lzutf8(base64.b64decode(d['d'])).decode('utf-8'))
    return d
if __name__ == '__main__':
    json.dump(load(sys.argv[1]), open(sys.argv[2], 'w'), indent=1)
