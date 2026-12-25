# takes away what shows where it shouldn't in a street that has been baked. No light picture moves, so it takes a second instead of a new light. button.py calls it at the end; by hand: python3 trim.py [folder with button.bin]
import json, os, sys
import numpy as np
MAT = (7.3, 50.7, 287.3, 353.7)   # the door mat somebody laid over the steps of number 12 (x, y): fallen leaves came through it, and black, because no light gets there

def trim(d):
    J = json.load(open(d + 'button.json')); buf = bytearray(open(d + 'button.bin', 'rb').read()); x0, x1, y0, y1 = MAT; gone = 0
    for q in J['meshes']:
        if q['lm'] != 'floor' or q['m'][:3] != 'aut': continue
        P = np.frombuffer(buf, '<i2', q['v'] * 4, q['p']).reshape(-1, 4) * q['q']; X = np.frombuffer(buf, '<u4' if q['v'] > 65535 else '<u2', q['i'], q['x']).reshape(-1, 3).copy(); x, y = P[X][..., 0], -P[X][..., 2]
        k = ((x > x0) & (x < x1) & (y > y0) & (y < y1)).any(1) & (X[:, 0] != X[:, 1]); X[k] = X[k][:, :1]; buf[q['x']:q['x'] + X.nbytes] = X.tobytes(); gone += int(k.sum())
    open(d + 'button.bin', 'wb').write(buf); print('TRIMMED', gone, 'leaves')

if __name__ == '__main__': trim(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'data', ''))
