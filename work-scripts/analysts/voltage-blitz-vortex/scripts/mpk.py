# Minimal MessagePack reader (no dependency) for RubyPlay's .gem packs.
import struct


def unpack(b, i=0):
    t = b[i]
    if t <= 0x7F:
        return t, i + 1
    if 0x80 <= t <= 0x8F:
        return _map(b, i + 1, t & 0x0F)
    if 0x90 <= t <= 0x9F:
        return _arr(b, i + 1, t & 0x0F)
    if 0xA0 <= t <= 0xBF:
        n = t & 0x1F
        return b[i + 1 : i + 1 + n].decode('utf8', 'replace'), i + 1 + n
    if t >= 0xE0:
        return t - 0x100, i + 1
    if t == 0xC0:
        return None, i + 1
    if t == 0xC2:
        return False, i + 1
    if t == 0xC3:
        return True, i + 1
    if t in (0xC4, 0xC5, 0xC6):
        w = {0xC4: 1, 0xC5: 2, 0xC6: 4}[t]
        n = int.from_bytes(b[i + 1 : i + 1 + w], 'big')
        s = i + 1 + w
        return bytes(b[s : s + n]), s + n
    if t in (0xC7, 0xC8, 0xC9):
        w = {0xC7: 1, 0xC8: 2, 0xC9: 4}[t]
        n = int.from_bytes(b[i + 1 : i + 1 + w], 'big')
        s = i + 2 + w
        return ('ext', b[i + 1 + w], bytes(b[s : s + n])), s + n
    if t == 0xCA:
        return struct.unpack('>f', b[i + 1 : i + 5])[0], i + 5
    if t == 0xCB:
        return struct.unpack('>d', b[i + 1 : i + 9])[0], i + 9
    if t in (0xCC, 0xCD, 0xCE, 0xCF):
        w = {0xCC: 1, 0xCD: 2, 0xCE: 4, 0xCF: 8}[t]
        return int.from_bytes(b[i + 1 : i + 1 + w], 'big'), i + 1 + w
    if t in (0xD0, 0xD1, 0xD2, 0xD3):
        w = {0xD0: 1, 0xD1: 2, 0xD2: 4, 0xD3: 8}[t]
        return int.from_bytes(b[i + 1 : i + 1 + w], 'big', signed=True), i + 1 + w
    if t in (0xD4, 0xD5, 0xD6, 0xD7, 0xD8):
        n = {0xD4: 1, 0xD5: 2, 0xD6: 4, 0xD7: 8, 0xD8: 16}[t]
        return ('ext', b[i + 1], bytes(b[i + 2 : i + 2 + n])), i + 2 + n
    if t in (0xD9, 0xDA, 0xDB):
        w = {0xD9: 1, 0xDA: 2, 0xDB: 4}[t]
        n = int.from_bytes(b[i + 1 : i + 1 + w], 'big')
        s = i + 1 + w
        return b[s : s + n].decode('utf8', 'replace'), s + n
    if t in (0xDC, 0xDD):
        w = 2 if t == 0xDC else 4
        return _arr(b, i + 1 + w, int.from_bytes(b[i + 1 : i + 1 + w], 'big'))
    if t in (0xDE, 0xDF):
        w = 2 if t == 0xDE else 4
        return _map(b, i + 1 + w, int.from_bytes(b[i + 1 : i + 1 + w], 'big'))
    raise ValueError('bad byte %x at %d' % (t, i))


def _arr(b, i, n):
    out = []
    for _ in range(n):
        v, i = unpack(b, i)
        out.append(v)
    return out, i


def _map(b, i, n):
    out = {}
    for _ in range(n):
        k, i = unpack(b, i)
        v, i = unpack(b, i)
        out[k] = v
    return out, i


def load(path):
    b = open(path, 'rb').read()
    v, i = unpack(b, 0)
    return v, i, len(b)
