"""Fit a webinar's dance loop and its music together (Marek 2026-12-20: "the music has to be in line with the video").

1. python dance_to_beat.py loop.mp4                          lists which tempo suits the dance (16 beats = 4 bars; pick a high score)
2. make the music at that tempo: instrumental, four-bar phrases, full groove from the first beat, about 45 s
3. python dance_to_beat.py loop.mp4 music.mp3 104 out_name   writes out_name_loop.mp4 and out_name_sound.mp3

The dance is retimed, never redrawn: every frame is an original one, shown a little longer or shorter so that the poses
land on the beat. The music is cut to exactly 4 dance loops; the page then keeps the dance on the music's clock.
Beat 1 of the music must be at 0.00 s (the tool checks). Needs ffmpeg on PATH, numpy, scipy, opencv-python.
"""
import subprocess, sys
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.signal import butter, find_peaks, sosfiltfilt

FPS, BEATS, SR = 24, 16, 44100


def read(path):
    v, fr = cv2.VideoCapture(path), []
    while True:
        ok, f = v.read()
        if not ok:
            return fr
        fr.append(f)


def accents(frames):
    """Moments where a dancer's movement stops (a pose), with a weight; left, middle and right dancer separately."""
    n = len(frames)
    g = [cv2.cvtColor(cv2.resize(f, (640, 356)), cv2.COLOR_BGR2GRAY) for f in frames]
    mag = np.array([np.linalg.norm(cv2.calcOpticalFlowFarneback(g[i], g[(i + 1) % n], None, .5, 3, 21, 3, 7, 1.5, 0), axis=2) for i in range(n)])
    hit = np.zeros(n)
    for a, b in ((30, 215), (215, 430), (430, 610)):
        e = mag[:, :, a:b].mean((1, 2))
        e = np.convolve(np.r_[e[-2:], e, e[:2]], [.1, .2, .4, .2, .1], 'valid')
        e /= e.mean()
        m, p = find_peaks(-np.r_[e, e, e], prominence=.1)
        for i, pr in zip(m, p['prominences']):
            if n <= i < 2 * n:
                for d in (-1, 0, 1):
                    hit[(i - n + d) % n] += pr * (1 if d == 0 else .6)
    pk, _ = find_peaks(hit, distance=3, height=.15)
    return pk, np.minimum(hit[pk] / np.median(hit[pk]), 2.5)


def solve(pk, w, n, bpm, lam=1.5):
    """Best way to put the poses on beats and half beats without playing any stretch slower than .68x or faster than 1.5x."""
    k, dt = BEATS * 2, 30 / bpm
    inner = [(int(p), x) for p, x in zip(pk, w) if 3 < p < n - 3]
    P, W = [0] + [p for p, _ in inner] + [n], [0] + [x for _, x in inner] + [0]
    best = {(0, 0): (0, None)}
    for j in range(1, len(P)):
        for g in range(1, k + 1):
            if (P[j] == n) != (g == k):
                continue
            for i in range(j):
                for h in range(max(0, g - 6), g):
                    r = (P[j] - P[i]) / FPS / ((g - h) * dt)
                    if (i, h) not in best or not .68 < r < 1.5:
                        continue
                    s = best[i, h][0] + W[j] * (1 if g % 2 == 0 else .55) - lam * np.log(r) ** 2 * (g - h) * 2
                    if (j, g) not in best or s > best[j, g][0]:
                        best[j, g] = (s, (i, h))
    key, path = (len(P) - 1, k), []
    if key not in best:
        return None
    score = best[key][0] / sum(W)
    while key:
        path.append((P[key[0]], key[1]))
        key = best[key][1]
    return score, path[::-1]


def main():
    frames = read(sys.argv[1])
    if len(frames) % FPS == 1:
        frames.pop()  # the last frame repeats the first
    n = len(frames)
    pk, w = accents(frames)
    if len(sys.argv) < 5:
        for bpm in range(96, 127, 2):
            r = solve(pk, w, n, bpm)
            print(bpm, 'bpm', f'{BEATS * 60 / bpm:.2f} s', f'score {r[0]:.2f}' if r else 'does not fit')
        return
    music, bpm, out = sys.argv[2], float(sys.argv[3]), sys.argv[4]
    r = solve(pk, w, n, bpm) or sys.exit('the dance does not fit this tempo')
    T = PchipInterpolator([p for p, _ in r[1]], [g * 30 / bpm for _, g in r[1]])(np.arange(n + 1))
    miss = np.abs((T[pk] / (30 / bpm) + .5) % 1 - .5) * 30 / bpm
    print(f'poses miss the beat by {(miss * w).sum() / w.sum() * 1000:.0f} ms on average')
    L = BEATS * 60 / bpm
    N = round(L * 60)
    h, wd = frames[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{wd}x{h}', '-r', f'{N / L:.6f}', '-i', '-', '-an',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', '28', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out + '_loop.mp4'], stdin=subprocess.PIPE)
    for i in np.clip(np.searchsorted(T, np.arange(N) / N * L + 1e-6, side='right') - 1, 0, n - 1):
        p.stdin.write(frames[i].tobytes())
    p.stdin.close()
    p.wait()
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', music, '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2)
    kick = np.abs(sosfiltfilt(butter(2, [40, 100], 'band', fs=SR, output='sos'), x.mean(1)))
    e = np.sqrt(np.convolve(kick ** 2, np.ones(441) / 441, 'same'))[::441]
    e = np.maximum(np.diff(e, prepend=0), 0)
    t = np.arange(len(e)) * .01
    ph = -np.angle((e * np.exp(-2j * np.pi * t * bpm / 60)).sum()) / (2 * np.pi) * 60000 / bpm
    print(f'kick drum sits {ph:+.0f} ms from the beat' + ('' if abs(ph) < 60 else ': trim the start of the music so beat 1 is at 0.00 s'))
    m, f = round(4 * L * SR), round(.02 * SR)
    if len(x) < m + f:
        sys.exit(f'the music is too short: {4 * L + .02:.1f} s needed')
    cut, ramp = x[:m].copy(), np.linspace(0, 1, f)[:, None]
    cut[:f] = x[:f] * ramp + x[m:m + f] * (1 - ramp)  # the end runs into the start
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'volume=-5dB', '-c:a', 'libmp3lame', '-b:a', '128k', out + '_sound.mp3'], input=cut.tobytes(), check=True)


if __name__ == '__main__':
    main()
