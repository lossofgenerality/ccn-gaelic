"""The strip of dark stone behind the Ogham on the front page's tiles (art/stone-band.jpg); it repeats sideways.

Needs:  pip install numpy pillow
Run:    python tools/stone_band.py art/stone-band.jpg
© Computational Classnotes · All rights reserved. No copying or cloning without written permission.
"""
import sys

import numpy as np
from PIL import Image

W, H = 1200, 160
rng = np.random.default_rng(11)
fx, fy = np.meshgrid(np.fft.fftfreq(W) * W, np.fft.fftfreq(H) * W)
f = np.hypot(fx, fy); f[0, 0] = 1


def rock(power, low):
    """Rough ground from random waves; being made of whole waves, it joins itself at the edges."""
    a = np.fft.ifft2(np.fft.fft2(rng.standard_normal((H, W))) * f ** -power * (f > low)).real
    return a / a.std()


height = rock(1.5, 6)
light = (np.roll(height, 1, 0) - height) * .8 + (np.roll(height, 1, 1) - height) * .5
shade = 1 + .20 * light / light.std() + .10 * rock(1.8, 3)
colour = np.array([74, 76, 70])[None, None] * shade[..., None]
lichen = np.clip((rock(1.7, 5) - 1.35) * 2.2, 0, 1)[..., None]
colour = colour * (1 - .45 * lichen) + np.array([150, 148, 120]) * shade[..., None] * .45 * lichen
Image.fromarray(np.clip(colour, 0, 255).astype(np.uint8)).save(sys.argv[1], quality=80)
