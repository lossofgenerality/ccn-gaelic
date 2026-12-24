"""The front page's standing stone: GAEILGE cut in Ogham along the edge, read from the bottom upwards.

An original model, built here from numbers alone (no photograph, no scan), and rendered with Blender's Cycles.
Needs:  pip install bpy numpy
Run:    python tools/render_ogham_stone.py art/ogham-stone.png [size] [samples]
© Computational Classnotes · All rights reserved. No copying or cloning without written permission.
"""
import math
import sys

import bpy
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'ogham-stone.png'
SIZE = int(sys.argv[2]) if len(sys.argv) > 2 else 1200
SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 160
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- noise
_LAT = rng.random((64, 64, 64)).astype(np.float32)


def noise(x, y, z):
    """Smooth value noise, -1 to 1."""
    xi, yi, zi = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int)
    fx, fy, fz = x - xi, y - yi, z - zi
    fx, fy, fz = (f * f * (3 - 2 * f) for f in (fx, fy, fz))
    r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (fx if dx else 1 - fx) * (fy if dy else 1 - fy) * (fz if dz else 1 - fz)
                r = r + w * _LAT[(xi + dx) & 63, (yi + dy) & 63, (zi + dz) & 63]
    return r * 2 - 1


def fbm(x, y, z, f, octaves):
    r, a = 0, 1.0
    for _ in range(octaves):
        r = r + a * noise(x * f + 11.3, y * f + 5.7, z * f + 3.1)
        f, a = f * 2.03, a * 0.5
    return r


def smooth(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- the inscription
# (group, strokes): 0 to the right of the edge, 1 to the left, 2 slanting across, 3 vowel notches on the edge.
LETTERS = {'g': (2, 2), 'a': (3, 1), 'e': (3, 4), 'i': (3, 5), 'l': (0, 2)}
WORD = 'gaeilge'
STEP, GAP, START = 0.064, 0.130, 0.44


def strokes():
    """Segments (s0, z0, s1, z1); s is the distance round the stone from the edge, positive to the right."""
    z, out = START, []
    for ch in WORD:
        group, n = LETTERS[ch]
        for k in range(n):
            y = z + k * STEP
            out.append({0: (0, y, .20, y), 1: (-.20, y, 0, y), 2: (.18, y - .045, -.18, y + .045), 3: (-.045, y, .045, y)}[group])
        z += (n - 1) * STEP + GAP
    return out


# ---------------------------------------------------------------- the stone
H = 2.62
NZ, NT = 1500, 1300
u = np.linspace(-1, 1, NT, endpoint=False)
theta = np.pi * (0.45 * u + 0.55 * u ** 3)            # finer towards the carved edge, which is at theta = 0
zz = np.linspace(-0.25, 1, NZ)
T, Zn = np.meshgrid(theta, zz)
Z = Zn * H
# cross-section: four flat faces, one edge towards the viewer
NORMALS = [(math.radians(43), .30), (math.radians(-47), .285), (math.radians(140), .27), (math.radians(-136), .29)]
p = 16.0
acc = 0
for a, d in NORMALS:
    dd = d * (1 + .05 * noise(Zn * 2.1 + a * 7, Zn * 0 + a, Zn * 0))
    acc = acc + (np.clip(np.cos(T - a), 0, None) / dd) ** p
R = acc ** (-1 / p)
taper = 1.06 - .20 * np.clip(Zn, 0, 1) ** 1.4
X0, Y0 = R * np.sin(T), -R * np.cos(T)                 # the edge looks along -Y, at the camera
top = H * .93
cap = np.sqrt(np.clip(1 - np.clip((Z - (top - .20)) / .20, 0, 1) ** 2.6, 0, 1))
scale = taper * cap
X, Y = X0 * scale, Y0 * scale
Zt = np.minimum(Z, top)
Zt = Zt + smooth(top - .5, top, Zt) * (.42 * X + .09 * noise(X * 5, Y * 5, X * 0))   # a slanting, broken top

s = np.zeros_like(T)
c = NT // 2
ds = np.hypot(np.diff(X, axis=1), np.diff(Y, axis=1))
cum = np.concatenate([np.zeros((NZ, 1)), np.cumsum(ds, axis=1)], axis=1)
s = cum - cum[:, c:c + 1]

broad = fbm(X, Y, Zt, 2.6, 3)
mid = fbm(X, Y, Zt, 11, 4)
fine = fbm(X, Y, Zt, 60, 4)
bed = noise(X * 3, Y * 3, Zt * 26 + 1.5 * broad)       # faint bedding of the rock
# the mason chose, or dressed, a smoother stretch for the letters
dressed = np.exp(-(s / .27) ** 4) * smooth(.15, .35, Zt) * (1 - smooth(2.05, 2.3, Zt))
mid, bed = mid * (1 - .6 * dressed), bed * (1 - .5 * dressed)
disp = .022 * broad + .010 * mid + .0035 * fine + .003 * bed
pits = smooth(.45, .9, noise(X * 38, Y * 38, Zt * 38)) * .007 * (1 - .8 * dressed)
chips = smooth(.35, .8, noise(X * 9 + 4, Y * 9, Zt * 9)) * np.exp(-(s / .03) ** 2) * .018
disp -= pits + chips

groove = np.zeros_like(s)
wob = .004 * noise(s * 25, Zt * 25, s * 0)
for s0, z0, s1, z1 in strokes():
    L2 = (s1 - s0) ** 2 + (z1 - z0) ** 2
    t = np.clip(((s - s0) * (s1 - s0) + (Zt - z0) * (z1 - z0)) / L2, 0, 1)
    d = np.hypot(s - s0 - t * (s1 - s0), Zt - z0 - t * (z1 - z0)) + wob
    width = .0205 * (1 + .10 * rng.standard_normal())
    groove = np.maximum(groove, 1 - smooth(width * .15, width, d))
disp -= .030 * groove

# push the surface along the outward direction of the cross-section
gx, gy = np.gradient(X, axis=1), np.gradient(Y, axis=1)
nx, ny = -gy, gx
ln = np.hypot(nx, ny) + 1e-9
nx, ny = nx / ln, ny / ln
flip = np.sign(nx * X + ny * Y)
nx, ny = nx * flip, ny * flip
X, Y = X + nx * disp * np.clip(cap * 1.2, 0, 1), Y + ny * disp * np.clip(cap * 1.2, 0, 1)
Zf = Zt + .012 * mid * (1 - cap)
Xl = X + .035 * Zf                                      # it leans a little, as old stones do

verts = np.stack([Xl, Y, Zf], -1).reshape(-1, 3).astype(np.float32)
i, j = np.meshgrid(np.arange(NZ - 1), np.arange(NT), indexing='ij')
j2 = (j + 1) % NT
quads = np.stack([i * NT + j, i * NT + j2, (i + 1) * NT + j2, (i + 1) * NT + j], -1).reshape(-1, 4)


def mesh(name, v, f, mat, attrs=None, smooth_shade=True):
    me = bpy.data.meshes.new(name)
    k = f.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel())
    me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', np.full(len(f), smooth_shade))
    for n, a in (attrs or {}).items():
        at = me.attributes.new(n, 'FLOAT_COLOR', 'POINT')
        rgba = np.ones((len(v), 4), np.float32); rgba[:, :3] = a
        at.data.foreach_set('color', rgba.ravel())
    me.update(calc_edges=True)
    ob = bpy.data.objects.new(name, me); me.materials.append(mat)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def material(name, rough=.9, haze=False, translucent=0.0):
    """Colour from the mesh's 'col'; with haze, it fades into the morning mist with distance."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = .25
    a = n.new('ShaderNodeAttribute'); a.attribute_name = 'col'
    l.new(a.outputs['Color'], b.inputs['Base Color'])
    out, last = n['Material Output'], b.outputs[0]
    if translucent:
        t = n.new('ShaderNodeBsdfTranslucent'); l.new(a.outputs['Color'], t.inputs['Color'])
        mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = translucent
        l.new(last, mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2]); last = mx.outputs[0]
    if haze:
        cd = n.new('ShaderNodeCameraData'); r = n.new('ShaderNodeMapRange')
        r.interpolation_type = 'SMOOTHSTEP'
        r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = 7, 95
        r.inputs['To Max'].default_value = .93
        e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = HAZE; e.inputs[1].default_value = 1
        mx = n.new('ShaderNodeMixShader')
        l.new(cd.outputs['View Distance'], r.inputs['Value']); l.new(r.outputs[0], mx.inputs[0])
        l.new(last, mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); last = mx.outputs[0]
    l.new(last, out.inputs['Surface'])
    return m


HAZE = (.80, .56, .36, 1)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def mix(a, b, t):
    return a + (np.asarray(b) - a) * t[..., None]


col = mix(np.full(X.shape + (3,), (.215, .200, .175)), (.34, .31, .265), smooth(-.6, .8, mid))
col = mix(col, (.13, .125, .115), smooth(.1, .9, fbm(X, Y, Zt, 5, 3)) * .6)
lichen = smooth(.34, .50, fbm(X + 3, Y, Zt, 7.5, 5)) * (1 - groove) * (1 - .55 * dressed)
col = mix(col, (.52, .52, .43), lichen * .65)
gold = smooth(.62, .74, fbm(X, Y + 9, Zt, 9, 5)) * (1 - groove) * (1 - .8 * dressed)
col = mix(col, (.60, .36, .07), gold * .8)
moss = smooth(.15, .75, fbm(X, Y, Zt + 7, 6, 4) + 1.0 - Zt * 2.3) * (1 - .7 * groove)
col = mix(col, (.075, .115, .030), moss * .85)
col = mix(col, (.055, .048, .040), groove * .72)               # soil and shadow gathered in the cuts
col *= (1 + .16 * fine)[..., None]
mesh('stone', verts, quads, material('stone', .88), {'col': np.clip(col, .01, 1).reshape(-1, 3)})


# ---------------------------------------------------------------- the ground, the hills and the grass
def ground_z(x, y):
    d = np.hypot(x, y)
    return .10 * np.exp(-(d / .8) ** 2) + .10 * fbm(x, y, x * 0, .55, 3) * smooth(.3, 3, d) - .0045 * np.clip(y, 0, 60) ** 1.35


n = 500
gxs = np.linspace(-1, 1, n); GX, GY = np.meshgrid(np.sign(gxs) * np.abs(gxs) ** 2.2 * 70, np.linspace(0, 1, n) ** 2.4 * 95 - 7)
GZ = ground_z(GX, GY)
i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij')
gq = np.stack([i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j], -1).reshape(-1, 4)
gc = mix(np.full(GX.shape + (3,), (.060, .085, .022)), (.13, .14, .045), smooth(-.5, .8, fbm(GX, GY, GX * 0, .8, 4)))
gmat = material('ground', 1, haze=True)
mesh('ground', np.stack([GX, GY, GZ], -1).reshape(-1, 3), gq, gmat, {'col': gc.reshape(-1, 3)})

for k, (dist, h, base, cc) in enumerate([(120, 13, -9, (.40, .30, .22)), (210, 27, -8, (.55, .40, .29)), (360, 52, -8, (.70, .51, .36))]):
    x = np.linspace(-dist * 1.3, dist * 1.3, 900)
    ridge = base + h * (.45 + .55 * fbm(x / dist * 2.2 + 20 * k, x * 0 + k, x * 0, 1.0, 5))
    v = np.concatenate([np.stack([x, x * 0 + dist, x * 0 - 60], -1), np.stack([x, x * 0 + dist, ridge], -1)])
    a = np.arange(899)
    hm = bpy.data.materials.new('hill'); hm.use_nodes = True
    e = hm.node_tree.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = cc + (1,)
    hm.node_tree.links.new(e.outputs[0], hm.node_tree.nodes['Material Output'].inputs['Surface'])
    mesh('hill', v, np.stack([a, a + 1, a + 901, a + 900], -1), hm)


def grass(count, rmin, rmax, h0):
    y = -5.2 + (rmax + 5.2) * rng.random(count) ** 1.6
    x = (rng.random(count) * 2 - 1) * (1.4 + .42 * (y + 5.6))
    keep = np.hypot(x - .0, y) > .30
    x, y = x[keep], y[keep]; m = len(x)
    clump = fbm(x, y, x * 0, 1.7, 3)
    h = h0 * (.55 + .6 * rng.random(m)) * (1 + .55 * clump) * (1 + .5 * np.exp(-((np.hypot(x, y) - .4) / .25) ** 2))
    a = rng.random(m) * 2 * np.pi; w = .0042 + .003 * rng.random(m); bend = h * (.25 + .5 * rng.random(m))
    b = rng.normal(.4, .9, m)
    z = ground_z(x, y) - .01
    P = []
    for t, ww in ((0, 1), (.45, .8), (.8, .45), (1, .04)):
        cx, cy, cz = x + np.cos(b) * bend * t * t, y + np.sin(b) * bend * t * t, z + h * (t - .18 * t * t)
        P += [np.stack([cx - np.cos(a) * w * ww, cy - np.sin(a) * w * ww, cz], -1), np.stack([cx + np.cos(a) * w * ww, cy + np.sin(a) * w * ww, cz], -1)]
    V = np.stack(P, 1).reshape(-1, 3); o = np.arange(m)[:, None] * 8
    F = np.concatenate([o + np.array([q, q + 1, q + 3, q + 2]) for q in (0, 2, 4)])
    g = np.array([.085, .135, .028]) * (.7 + .7 * rng.random((m, 1)))
    dry = (rng.random(m) < .22)[:, None]
    g = np.where(dry, np.array([.34, .27, .11]) * (.7 + .5 * rng.random((m, 1))), g)
    C = np.repeat(g[:, None, :], 8, 1) * np.linspace(.45, 1.35, 4).repeat(2)[None, :, None]
    mesh('grass', V, F, material('grass', .6, haze=True, translucent=.4), {'col': np.clip(C, 0, 1).reshape(-1, 3)})


grass(260000, 0, 16, .15)

# ---------------------------------------------------------------- light, sky, camera
wd = bpy.data.worlds.new('sky'); sc.world = wd; wd.use_nodes = True
N, K = wd.node_tree.nodes, wd.node_tree.links
tc, sep, ramp = N.new('ShaderNodeTexCoord'), N.new('ShaderNodeSeparateXYZ'), N.new('ShaderNodeValToRGB')
K.new(tc.outputs['Generated'], sep.inputs[0]); K.new(sep.outputs['Z'], ramp.inputs[0])
el = ramp.color_ramp.elements
el[0].position, el[0].color = 0, (1.0, .62, .30, 1)
el[1].position, el[1].color = 1, (.07, .15, .24, 1)
for pos, c4 in ((.07, (.95, .52, .27, 1)), (.17, (.50, .40, .36, 1)), (.32, (.11, .20, .26, 1))):
    x = el.new(pos); x.color = c4
K.new(ramp.outputs[0], N['Background'].inputs[0]); N['Background'].inputs[1].default_value = .85


def sun(az, elev, strength, colour, angle):
    """az: degrees from the viewer's direction, negative to the left."""
    d = bpy.data.lights.new('sun', 'SUN'); d.energy = strength; d.color = colour; d.angle = math.radians(angle)
    o = bpy.data.objects.new('sun', d); sc.collection.objects.link(o)
    o.rotation_euler = (math.radians(90 - elev), 0, math.radians(az))


sun(-25, 40, 5.0, (1, .80, .56), 1.2)                  # low sun over the viewer's left shoulder, raking the cuts
sun(152, 14, 5.0, (1, .62, .34), 3)                    # glow from behind, along the outline and the grass

cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co); sc.camera = co
co.location = (0.04, -5.6, 1.24); co.rotation_euler = (math.radians(90.6), 0, 0)
cam.lens = 72; cam.sensor_width = 36; cam.clip_end = 2000
cam.dof.use_dof = True; cam.dof.focus_distance = 5.25; cam.dof.aperture_fstop = 1.6

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPLES
sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .02
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5
sc.render.resolution_x = sc.render.resolution_y = SIZE
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.image_settings.file_format = 'PNG'
import os
sc.render.filepath = os.path.abspath(OUT)
bpy.ops.render.render(write_still=True)
