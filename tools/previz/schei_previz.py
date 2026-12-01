# The Funky Holders — Șchei previz (greybox). Builds the place, characters, 13 camera moves.
# Run inside Blender 5.1 (Scripting tab ▸ Run) or headless with bpy. Units: metres, Z up.
import bpy, bmesh, math, random, sys, os
from mathutils import Vector

FPS = 24
random.seed(7)

# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.name = "Schei_previz"
sc.render.fps = FPS
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'
sh.show_shadows = True; sh.shadow_intensity = 0.55
sh.show_cavity = True; sh.cavity_type = 'WORLD'
sh.background_type = 'WORLD'
sc.display.render_aa = '5'
try:
    sh.use_dof = True
except Exception:
    pass
world = bpy.data.worlds.new("World"); sc.world = world

# ---------------------------------------------------------------- helpers
MATS = {}
def mat(name, rgb):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.diffuse_color = (*rgb, 1); MATS[name] = m; return m

def link(o, m):
    o.data.materials.append(m); return o

def box(name, c, size, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size; return link(o, m)

def cyl(name, c, r, h, m, v=16, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=c, rotation=rot)
    o = bpy.context.object; o.name = name; return link(o, m)

def cone(name, c, r, h, m, v=8):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=0, depth=h, location=c)
    o = bpy.context.object; o.name = name; return link(o, m)

def ball(name, c, r, m, seg=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, radius=r, location=c)
    o = bpy.context.object; o.name = name; return link(o, m)

def plane(name, c, sx, sy, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1); return link(o, m)

def empty(name, c=(0,0,0)):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.location = c; return e

def key(o, attr, f, val=None):
    if val is not None: setattr(o, attr, val)
    o.keyframe_insert(attr, frame=f)

def parent(children, p):
    bpy.context.view_layer.update()
    for ch in children:
        ch.parent = p; ch.matrix_parent_inverse = p.matrix_world.inverted()

# ---------------------------------------------------------------- palette (from Sonia's photos)
M = dict(
    ground=mat("ground_forest", (0.16, 0.24, 0.12)),
    yellow=mat("wall_butter_yellow", (0.93, 0.78, 0.42)),
    brick=mat("band_brick_red", (0.55, 0.16, 0.10)),
    frame=mat("window_frame_red", (0.62, 0.13, 0.10)),
    glass=mat("window_glass_warm", (1.0, 0.72, 0.35)),
    roof=mat("roof_dark_brown", (0.22, 0.12, 0.08)),
    wood=mat("eaves_dark_wood", (0.25, 0.14, 0.08)),
    deck=mat("terrace_red_deck", (0.50, 0.12, 0.09)),
    black=mat("railing_black", (0.03, 0.03, 0.03)),
    globe=mat("globe_lamp_white", (1.0, 0.98, 0.92)),
    fir=mat("fir_green", (0.08, 0.20, 0.10)),
    trunk=mat("trunk", (0.18, 0.11, 0.07)),
    autumn=mat("beech_autumn_gold", (0.85, 0.55, 0.12)),
    autumn2=mat("beech_autumn_orange", (0.80, 0.33, 0.08)),
    vwall=mat("village_white", (0.88, 0.86, 0.82)),
    vroof=mat("village_red_roof", (0.62, 0.17, 0.10)),
    sun=mat("sun_disc", (1.0, 0.86, 0.55)),
    kyellow=mat("kitchen_sunflower_yellow", (0.95, 0.70, 0.12)),
    cherry=mat("kitchen_cherry_red", (0.38, 0.05, 0.06)),
    tile=mat("floor_diamond_tiles", (0.78, 0.55, 0.35)),
    tabletop=mat("table_black", (0.04, 0.04, 0.04)),
    burgundy=mat("seat_burgundy_leather", (0.32, 0.05, 0.08)),
    bamboo=mat("board_bamboo", (0.82, 0.65, 0.38)),
    steel=mat("steel_pot", (0.62, 0.64, 0.66)),
    wax=mat("wax_gold", (1.0, 0.80, 0.35)),
    potdots=mat("pot_polka_dot_white_rim", (0.96, 0.92, 0.86)),
    terracotta=mat("pot_terracotta", (0.72, 0.36, 0.20)),
    melon=mat("pot_watermelon_red", (0.80, 0.12, 0.12)),
    bluepot=mat("pot_rustic_blue", (0.13, 0.25, 0.60)),
    flame=mat("flame", (1.0, 0.70, 0.20)),
    white=mat("wall_white", (0.90, 0.89, 0.86)),
    stairs=mat("stairs_terracotta", (0.66, 0.30, 0.14)),
    pine=mat("attic_pine_honey", (0.80, 0.52, 0.22)),
    sky=mat("backdrop_sky", (0.70, 0.66, 0.80)),
    night=mat("backdrop_night", (0.10, 0.08, 0.20)),
    lights=mat("village_lights", (1.0, 0.80, 0.40)),
    # characters
    sweater=mat("sonia_cobalt_sweater", (0.08, 0.18, 0.62)),
    hair=mat("sonia_honey_hair", (0.85, 0.62, 0.30)),
    pants=mat("sonia_dark_trousers", (0.05, 0.05, 0.07)),
    skin=mat("skin", (0.90, 0.68, 0.55)),
    snow=mat("snow_dog_white", (0.95, 0.93, 0.90)),
    chestnut=mat("snow_dog_chestnut", (0.55, 0.25, 0.10)),
    yoko=mat("yoko_tabby_grey", (0.45, 0.40, 0.33)),
    yokow=mat("yoko_white_chest", (0.95, 0.94, 0.92)),
    leaf=mat("golden_leaf", (1.0, 0.62, 0.05)),
    match=mat("match_wood", (0.85, 0.70, 0.45)),
    matchhead=mat("match_head", (0.75, 0.10, 0.08)),
    darktable=mat("table_dark_wood", (0.20, 0.11, 0.06)),
)

# ---------------------------------------------------------------- terrain: house plateau, steep slope behind, valley in front, opposite mountain
def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def H(x, y):
    z = 0.0
    if y > 8: z += (y - 8) * 0.85 + 2.5 * math.sin(x * 0.07) * smooth(8, 30, y)
    z -= 26 * smooth(-7, -55, y)
    z += 95 * smooth(-95, -175, y) + 6 * math.sin(x * 0.05 + 1.3) * smooth(-95, -150, y)
    z += 0.6 * math.sin(x * 0.21) * math.cos(y * 0.17) * (1 - smooth(-6, 6, abs(y) * -1 + 6))
    return z

def terrain():
    nx, ny = 110, 120; x0, x1, y0, y1 = -170, 170, -200, 110
    me = bpy.data.meshes.new("terrain"); bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        y = y0 + (y1 - y0) * j / ny
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; vs.append(bm.verts.new((x, y, H(x, y))))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; bm.faces.new((vs[a], vs[a + 1], vs[a + nx + 2], vs[a + nx + 1]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("Terrain", me); sc.collection.objects.link(o); link(o, M["ground"]); return o
TERRAIN = terrain()

# ---------------------------------------------------------------- the house (front facade faces -Y / the valley)
HOUSE = []
def facade():
    # body: footprint x -6..6, y 0..8; two floors 0..6.2
    HOUSE.append(box("House_body", (0, 4, 3.1), (12, 8, 6.2), M["yellow"]))
    HOUSE.append(box("House_brick_band", (0, 4, 0.75), (12.15, 8.15, 1.5), M["brick"]))
    HOUSE.append(box("House_brick_band_floor2", (0, 4, 3.4), (12.12, 8.12, 0.35), M["brick"]))
    # gable roof, ridge along X
    for s in (-1, 1):
        r = box(f"Roof_{'front' if s<0 else 'back'}", (0, 4 + s * 2.2, 8.0), (13.2, 5.4, 0.25), M["roof"], rot=(s * math.radians(-38), 0, 0)); HOUSE.append(r)
    # small dormers on the front roof
    for x in (-3.6, 0.0, 3.6):
        HOUSE.append(box("Dormer", (x, 1.3, 7.6), (1.6, 1.4, 1.5), M["yellow"]))
        HOUSE.append(box("Dormer_roof", (x, 1.3, 8.45), (1.9, 1.7, 0.2), M["roof"], rot=(0, 0, 0)))
        HOUSE.append(box("Dormer_window", (x, 0.58, 7.6), (0.8, 0.06, 0.9), M["glass"]))
    # windows with thick red frames on the front facade (y = 0)
    for x, z in ((-3.2, 1.7), (3.4, 1.7), (-3.2, 4.6), (0.0, 4.6), (3.4, 4.6)):
        HOUSE.append(box("Win_frame", (x, -0.06, z), (1.5, 0.12, 1.5), M["frame"]))
        HOUSE.append(box("Win_glass", (x, -0.12, z), (1.05, 0.04, 1.05), M["glass"]))
    # door + small brown awning + lantern
    HOUSE.append(box("Door", (0.6, -0.06, 1.15), (1.1, 0.12, 2.3), M["wood"]))
    HOUSE.append(box("Awning", (0.6, -0.55, 2.55), (1.8, 1.0, 0.08), M["wood"], rot=(math.radians(-15), 0, 0)))
    HOUSE.append(box("Lantern", (1.5, -0.15, 2.0), (0.18, 0.18, 0.3), M["black"]))
    HOUSE.append(cyl("Stone_step_halfmoon", (0.6, -0.55, 0.06), 0.65, 0.12, M["white"], v=24))
    # attic balcony (front, centre) for shot 12
    HOUSE.append(box("Attic_balcony_floor", (0, -0.8, 6.25), (2.8, 1.6, 0.12), M["wood"]))
    for x in (-1.35, 1.35):
        HOUSE.append(box("Attic_balcony_side", (x, -0.8, 6.75), (0.06, 1.6, 0.9), M["wood"]))
    HOUSE.append(box("Attic_balcony_front", (0, -1.58, 6.75), (2.8, 0.06, 0.9), M["wood"]))
    HOUSE.append(box("Attic_balcony_door", (0, -0.02, 7.1), (1.1, 0.06, 1.9), M["glass"]))
facade()

def terrace():
    # long glossy brick-red deck along the front, railing with white globe lamps
    box("Terrace_deck", (0, -1.6, -0.1), (19, 3.2, 0.2), M["deck"])
    xs = [x * 1.2 for x in range(-8, 9)]
    for x in xs:
        cyl("Rail_post", (x, -3.15, 0.55), 0.03, 1.1, M["black"], v=6)
    box("Rail_top", (0, -3.15, 1.1), (19.2, 0.05, 0.05), M["black"])
    box("Rail_mid", (0, -3.15, 0.6), (19.2, 0.03, 0.03), M["black"])
    for x in (-8.4, -4.2, 0.0, 4.2, 8.4):
        cyl("Lamp_post", (x, -3.15, 0.75), 0.05, 1.5, M["black"], v=8)
        ball("Globe_lamp", (x, -3.15, 1.62), 0.2, M["globe"])
    for s in (-1, 1):
        box("Rail_side", (s * 9.6, -1.6, 1.1), (0.05, 3.2, 0.05), M["black"])
terrace()

# ---------------------------------------------------------------- forest, village, sun
def fir(x, y, s=1.0, mname="fir"):
    z = H(x, y)
    cyl("Fir_trunk", (x, y, z + 1.0 * s), 0.25 * s, 2.0 * s, M["trunk"], v=6)
    cone("Fir", (x, y, z + 6.5 * s), 2.4 * s, 10 * s, M[mname])

def beech(x, y, s=1.0):
    z = H(x, y)
    cyl("Beech_trunk", (x, y, z + 1.5 * s), 0.3 * s, 3 * s, M["trunk"], v=6)
    ball("Beech", (x, y, z + 5 * s), 3.0 * s, M[random.choice(["autumn", "autumn2", "autumn"])], seg=8)

def keepout(x, y):
    return (-12 < x < 12 and -9 < y < 12)

for _ in range(520):  # slope behind + sides of the house
    x, y = random.uniform(-150, 150), random.uniform(-40, 105)
    if keepout(x, y) or (-60 < y < -38 and abs(x) < 55): continue
    (fir if random.random() < 0.72 else beech)(x, y, random.uniform(0.8, 1.35))
for _ in range(520):  # the opposite mountain
    x, y = random.uniform(-170, 170), random.uniform(-195, -95)
    (fir if random.random() < 0.6 else beech)(x, y, random.uniform(1.0, 1.6))
for x, y in ((11, -15), (14, -21), (-13, -12), (8, -24), (17, -26)):  # foreground firs for parallax in shot 03
    fir(x, y, 1.1)

VILLAGE_LIGHTS = []
for _ in range(34):
    x, y = random.uniform(-60, 60), random.uniform(-72, -44)
    z = H(x, y); w, d = random.uniform(5, 9), random.uniform(5, 8)
    box("Village_house", (x, y, z + 2), (w, d, 4), M["vwall"])
    box("Village_roof", (x, y, z + 4.6), (w + 0.6, d + 0.6, 1.4), M["vroof"])
    VILLAGE_LIGHTS.append(ball("Village_window_light", (x, y - d / 2 - 0.05, z + 2.2), 0.45, M["lights"], seg=8))

SUN = ball("Sun", (14, -190, 60), 9, M["sun"], seg=24)

# ---------------------------------------------------------------- characters (simple proxies, readable silhouettes)
def make_sonia(name, loc):
    root = empty(name, loc)
    parts = [
        cyl(name + "_legs", (loc[0], loc[1], loc[2] + 0.45), 0.13, 0.9, M["pants"], v=10),
        cyl(name + "_sweater", (loc[0], loc[1], loc[2] + 1.15), 0.2, 0.55, M["sweater"], v=12),
        ball(name + "_head", (loc[0], loc[1], loc[2] + 1.58), 0.12, M["hair"]),
        box(name + "_long_hair", (loc[0], loc[1] + 0.13, loc[2] + 1.15), (0.34, 0.07, 0.75), M["hair"]),
    ]
    parent(parts, root); return root

def make_snow(name, loc, sitting=False):
    root = empty(name, loc)
    h = 0.55 if not sitting else 0.45
    parts = [
        box(name + "_body", (loc[0], loc[1], loc[2] + h), (0.8, 0.34, 0.36), M["snow"], rot=(0, math.radians(-25 if sitting else 0), 0)),
        box(name + "_head", (loc[0] + 0.48, loc[1], loc[2] + h + 0.28), (0.28, 0.24, 0.24), M["chestnut"]),
        box(name + "_muzzle", (loc[0] + 0.66, loc[1], loc[2] + h + 0.22), (0.14, 0.16, 0.13), M["snow"]),
        box(name + "_ear_l", (loc[0] + 0.45, loc[1] + 0.14, loc[2] + h + 0.22), (0.1, 0.03, 0.2), M["chestnut"]),
        box(name + "_ear_r", (loc[0] + 0.45, loc[1] - 0.14, loc[2] + h + 0.22), (0.1, 0.03, 0.2), M["chestnut"]),
    ]
    for dx in (-0.3, 0.3):
        for dy in (-0.12, 0.12):
            parts.append(cyl(name + "_leg", (loc[0] + dx, loc[1] + dy, loc[2] + h / 2), 0.05, h, M["snow"], v=6))
    parent(parts, root); return root

def make_yoko(name, loc):
    root = empty(name, loc)
    parts = [
        box(name + "_body", (loc[0], loc[1], loc[2] + 0.14), (0.36, 0.14, 0.16), M["yoko"]),
        box(name + "_chest", (loc[0] + 0.17, loc[1], loc[2] + 0.12), (0.06, 0.13, 0.14), M["yokow"]),
        box(name + "_head", (loc[0] + 0.22, loc[1], loc[2] + 0.28), (0.13, 0.13, 0.12), M["yoko"]),
        box(name + "_tail", (loc[0] - 0.22, loc[1], loc[2] + 0.02), (0.04, 0.04, 0.3), M["yoko"]),
    ]
    parent(parts, root); return root

# ---------------------------------------------------------------- interior sets (built far below the landscape so they never clash)
K = Vector((0, 0, -500))     # kitchen
S = Vector((0, 0, -1000))    # stairs + pine attic
MT = Vector((0, 0, -1500))   # the match table (black void)

def kitchen():
    o = K
    box("K_floor_tiles", o + Vector((0, 2, -0.05)), (5, 4, 0.1), M["tile"])
    box("K_ceiling", o + Vector((0, 2, 2.75)), (5, 4, 0.1), M["white"])
    box("K_beam", o + Vector((0, 2, 2.62)), (5, 0.2, 0.18), M["wood"])
    box("K_wall_back", o + Vector((0, 4.05, 1.35)), (5, 0.1, 2.7), M["kyellow"])
    for s in (-1, 1): box("K_wall_side", o + Vector((s * 2.55, 2, 1.35)), (0.1, 4, 2.7), M["kyellow"])
    # front wall with the work window (x -1..1, z 0.95..2.2) looking onto the terrace
    box("K_wall_front_L", o + Vector((-1.8, -0.05, 1.35)), (1.6, 0.1, 2.7), M["kyellow"])
    box("K_wall_front_R", o + Vector((1.8, -0.05, 1.35)), (1.6, 0.1, 2.7), M["kyellow"])
    box("K_wall_front_low", o + Vector((0, -0.05, 0.47)), (2.0, 0.1, 0.95), M["kyellow"])
    box("K_wall_front_top", o + Vector((0, -0.05, 2.45)), (2.0, 0.1, 0.5), M["kyellow"])
    box("K_window_frame", o + Vector((0, -0.12, 1.57)), (2.1, 0.06, 1.35), M["wood"])
    box("K_window_hole", o + Vector((0, -0.16, 1.57)), (1.9, 0.08, 1.15), M["sky"])  # replaced by view below
    bpy.data.objects.remove(bpy.data.objects["K_window_hole"])
    # cherry-red cabinets along the back wall, stove on the right
    box("K_cabinets_low", o + Vector((-0.6, 3.7, 0.45)), (3.6, 0.6, 0.9), M["cherry"])
    box("K_cabinets_high", o + Vector((-0.6, 3.82, 1.95)), (3.6, 0.35, 0.7), M["cherry"])
    box("K_stove", o + Vector((1.9, 3.1, 0.45)), (0.7, 0.7, 0.9), M["black"])
    cyl("K_wax_pot", o + Vector((1.9, 3.1, 1.0)), 0.16, 0.18, M["steel"])
    cyl("K_wax_in_pot", o + Vector((1.9, 3.1, 1.08)), 0.14, 0.02, M["wax"])
    # black table + burgundy seat under the window + bamboo board with three pots
    box("K_table", o + Vector((-1.2, 2.0, 0.74)), (1.3, 0.85, 0.06), M["tabletop"])
    for dx in (-0.55, 0.55):
        for dy in (-0.35, 0.35): cyl("K_table_leg", o + Vector((-1.2 + dx, 2.0 + dy, 0.37)), 0.03, 0.74, M["tabletop"], v=6)
    box("K_seat", o + Vector((0, 0.35, 0.23)), (1.8, 0.55, 0.46), M["burgundy"])
    box("K_board", o + Vector((0, 0.35, 0.48)), (0.7, 0.3, 0.03), M["bamboo"])
    for dx, mm in ((-0.2, "potdots"), (0.0, "melon"), (0.2, "bluepot")):
        cyl("K_pot_" + mm, o + Vector((dx, 0.35, 0.55)), 0.06, 0.11, M[mm], v=12)
    # outside the window: the terrace railing, a globe lamp, the misty forest, the sky
    box("K_out_deck", o + Vector((0, -1.6, -0.1)), (8, 3.0, 0.2), M["deck"])
    for x in [i * 1.2 for i in range(-3, 4)]: cyl("K_out_post", o + Vector((x, -3.0, 0.55)), 0.03, 1.1, M["black"], v=6)
    box("K_out_rail", o + Vector((0, -3.0, 1.1)), (8, 0.05, 0.05), M["black"])
    cyl("K_out_lamp_post", o + Vector((0.9, -3.0, 0.75)), 0.05, 1.5, M["black"], v=8)
    ball("K_out_globe", o + Vector((0.9, -3.0, 1.62)), 0.2, M["globe"])
    for _ in range(40):
        x, y = random.uniform(-25, 25), random.uniform(-40, -8)
        cone("K_out_fir", o + Vector((x, y, -6 + 5)), 2.0, 10, M["fir"])
    plane("K_out_sky", o + Vector((0, -55, 8)), 140, 60, M["sky"], rot=(math.radians(90), 0, 0))
kitchen()

def stairs_attic():
    o = S
    n, rise, run = 14, 0.22, 0.3
    for i in range(n):
        box("St_step", o + Vector((0, 0.15 + i * run, rise * (i + 0.5))), (1.1, run, rise * (i + 1)), M["stairs"])
        bpy.context.object.location.z = o.z + rise * (i + 1) / 2
    for s in (-1, 1): box("St_wall", o + Vector((s * 0.62, 2.2, 2.5)), (0.1, 5.0, 5.0), M["white"])
    top = o + Vector((0, 4.4, n * rise))
    # pine attic: floor, two slanted ceiling planes, side walls, far wall with balcony door
    box("At_floor", top + Vector((0, 3.0, -0.05)), (6, 6, 0.1), M["pine"])
    for s in (-1, 1):
        box("At_ceiling", top + Vector((s * 1.6, 3.0, 2.0)), (3.6, 6, 0.08), M["pine"], rot=(0, s * math.radians(-42), 0))
        box("At_kneewall", top + Vector((s * 2.95, 3.0, 0.45)), (0.08, 6, 0.9), M["pine"])
    box("At_far_wall_L", top + Vector((-1.9, 6.0, 1.6)), (2.6, 0.08, 3.2), M["pine"])
    box("At_far_wall_R", top + Vector((1.9, 6.0, 1.6)), (2.6, 0.08, 3.2), M["pine"])
    box("At_far_wall_top", top + Vector((0, 6.0, 2.7)), (1.2, 0.08, 1.0), M["pine"])
    box("At_balcony", top + Vector((0, 6.8, -0.05)), (2.6, 1.5, 0.1), M["pine"])
    box("At_balcony_rail", top + Vector((0, 7.5, 0.5)), (2.6, 0.06, 0.9), M["wood"])
    plane("At_night_view", top + Vector((0, 40, 2)), 120, 50, M["night"], rot=(math.radians(90), 0, 0))
    for _ in range(25):
        x, y = random.uniform(-20, 20), random.uniform(15, 35)
        cone("At_out_fir", top + Vector((x, y, -4)), 1.8, 9, M["fir"])
    for _ in range(18):
        ball("At_far_light", top + Vector((random.uniform(-25, 25), 38, random.uniform(-6, -2))), 0.25, M["lights"], seg=6)
    return top
ATTIC_TOP = stairs_attic()

def match_set():
    o = MT
    plane("M_table", o, 3, 3, M["darktable"])
    cyl("M_pot", o + Vector((0.35, 0.15, 0.06)), 0.07, 0.12, M["potdots"])
    cyl("M_wick", o + Vector((0.35, 0.15, 0.14)), 0.004, 0.04, M["white"], v=6)
match_set()

# ---------------------------------------------------------------- camera rig
CAMS = []
def camera(name, lens=35):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_start = 0.02; cd.clip_end = 2000
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c)
    t = empty(name + "_target")
    con = c.constraints.new('TRACK_TO'); con.target = t; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    CAMS.append(c); return c, t

def move(c, t, f0, f1, p0, p1, t0, t1, mid=None):
    """Feathered (ease-in/out) camera move from p0->p1 looking t0->t1. mid = (frac, p, t) optional."""
    key(c, "location", f0, Vector(p0)); key(t, "location", f0, Vector(t0))
    if mid:
        fm = int(f0 + (f1 - f0) * mid[0])
        key(c, "location", fm, Vector(mid[1])); key(t, "location", fm, Vector(mid[2]))
    key(c, "location", f1, Vector(p1)); key(t, "location", f1, Vector(t1))

# ---------------------------------------------------------------- shot list (seconds) — see scenariu-schei.html
SHOTS = [
    ("01", "Intuneric, chibritul", 4), ("02", "Soarele peste Carpati", 5), ("03", "Casa ascunsa", 6),
    ("04", "Pe terasa, din spate", 7), ("05", "Frunza", 6), ("06", "Aburul", 6), ("07", "Bulina roz", 5),
    ("07b", "Fitilul, rack focus", 4), ("08", "Turnarea", 7), ("08b", "Arc 180, turnarea", 7),
    ("08c", "De sus, ceara umple ghivecele", 5), ("09", "Timpul", 5), ("09b", "Randul de lumanari, travling", 5),
    ("10", "Prima flacara", 7), ("10b", "Dolly zoom pe flacara", 4), ("10c", "Arderea, arc 180", 8),
    ("10d", "In flacara", 3), ("11", "Lumina urca", 8), ("12", "Balconul, noaptea", 6), ("13", "Iarna", 6),
]
START = {}; NAMES = {}; f = 1
for code, name, secs in SHOTS:
    START[code] = (f, f + secs * FPS - 1); NAMES[code] = f"{code} {name}"; f += secs * FPS
sc.frame_start, sc.frame_end = 1, f - 1

def marker(code, cam):
    m = sc.timeline_markers.new(NAMES[code], frame=START[code][0]); m.camera = cam

# world colour per shot (Block's colour script: violet dawn outside, warm inside, blue evening, night)
WORLD = {"01": (0.0, 0.0, 0.0), "02": (0.62, 0.50, 0.72), "03": (0.56, 0.60, 0.66), "04": (0.66, 0.55, 0.74),
         "05": (0.62, 0.62, 0.66), "06": (0.20, 0.15, 0.10), "07": (0.20, 0.15, 0.10), "08": (0.20, 0.15, 0.10),
         "09": (0.10, 0.14, 0.30), "10": (0.03, 0.02, 0.05), "11": (0.02, 0.02, 0.04), "12": (0.08, 0.06, 0.20),
         "13": (0.45, 0.50, 0.62), "07b": (0.20, 0.15, 0.10), "08b": (0.20, 0.15, 0.10), "08c": (0.20, 0.15, 0.10),
         "09b": (0.14, 0.12, 0.16), "10b": (0.03, 0.02, 0.05), "10c": (0.01, 0.01, 0.03), "10d": (0.01, 0.01, 0.03)}
for code, rgb in WORLD.items():
    a, b = START[code]
    world.color = rgb; world.keyframe_insert("color", frame=a)
    world.keyframe_insert("color", frame=b)

# ---- 01 match in the dark: ECU, static
a, b = START["01"]
c, t = camera("CAM_01_match", lens=60)
move(c, t, a, b, MT + Vector((-0.05, -0.75, 0.22)), MT + Vector((0.05, -0.62, 0.2)), MT + Vector((0.05, 0, 0.1)), MT + Vector((0.25, 0.1, 0.1)))
hand = box("M_hand_sleeve", MT + Vector((-0.45, 0, 0.12)), (0.5, 0.12, 0.12), M["sweater"])
fingers = box("M_hand", MT + Vector((-0.12, 0, 0.12)), (0.14, 0.1, 0.07), M["skin"])
stick = cyl("M_match", MT + Vector((0.02, 0, 0.12)), 0.006, 0.16, M["match"], v=6, rot=(0, math.radians(90), 0))
flame1 = ball("M_flame", MT + Vector((0.11, 0, 0.13)), 0.03, M["flame"])
grp = empty("M_hand_group", MT); parent([hand, fingers, stick, flame1], grp)
key(grp, "location", a, MT); key(grp, "location", a + 40, MT); key(grp, "location", b, MT + Vector((0.22, 0.12, 0.06)))
key(flame1, "scale", a, (0.01, 0.01, 0.01)); key(flame1, "scale", a + 20, (0.01, 0.01, 0.01)); key(flame1, "scale", a + 28, (1.6, 1.6, 2.2)); key(flame1, "scale", a + 40, (1, 1, 1.5))
marker("01", c)

# ---- 02 sun over the Carpathians: drone descending out of the clouds, looking at the far ridge
a, b = START["02"]
c, t = camera("CAM_02_sun", lens=35)
move(c, t, a, b, (0, -18, 78), (2, -24, 52), (8, -170, 108), (8, -170, 98))
key(SUN, "location", a, Vector((14, -200, 96))); key(SUN, "location", b, Vector((14, -200, 116)))
marker("02", c)

# ---- 03 the hidden house: crane from high among the firs, general -> particular, ends on the warm window
a, b = START["03"]
c, t = camera("CAM_03_house", lens=35)
move(c, t, a, b, (20, -30, 24), (4, -12.5, 3.2), (0, 6, 8), (-3.2, 0, 1.8), mid=(0.55, (13, -21, 12), (-1, 3, 4)))
marker("03", c)

# ---- 04 on the terrace, from behind: track along the deck behind the three of them, looking out at the valley
a, b = START["04"]
c, t = camera("CAM_04_terrace", lens=32)
sonia_t = make_sonia("Sonia_terrace", (0.0, -2.5, 0.0))
snow_t = make_snow("Snow_terrace", (-0.55, -2.4, 0.0), sitting=True); snow_t.rotation_euler.z = math.radians(-90)
yoko_t = make_yoko("Yoko_terrace", (0.9, -3.15, 1.12)); yoko_t.rotation_euler.z = math.radians(-90)
move(c, t, a, b, (-6.5, -0.5, 1.7), (-0.6, -0.35, 1.65), (-0.4, -3.0, 1.1), (0.25, -3.6, 1.15))
marker("04", c)

# ---- 05 the leaf: Snow chases it along the deck, the leaf flies in through the kitchen window (x = -3.2)
a, b = START["05"]
c, t = camera("CAM_05_leaf", lens=24)
snow_r = make_snow("Snow_running", (-0.55, -2.3, 0.0)); snow_r.rotation_euler.z = math.radians(160)
key(snow_r, "location", a, Vector((-0.2, -2.4, 0))); key(snow_r, "location", b, Vector((-3.0, -1.0, 0)))
# hide the sitting Snow during the chase, and the running Snow outside shot 05
for o_, vis in ((snow_t, [(START["04"][0], False), (a, True)]), (snow_r, [(1, True), (a, False), (b + 1, True)])):
    for fr, hidden in vis:
        for ch in [o_] + list(o_.children):
            ch.hide_render = hidden; ch.keyframe_insert("hide_render", frame=fr)
leaf = plane("Golden_leaf", (0.6, -3.6, 2.3), 0.12, 0.08, M["leaf"])
key(leaf, "location", a, Vector((0.8, -3.8, 2.4)))
key(leaf, "location", a + 50, Vector((-0.8, -2.6, 1.3)))
key(leaf, "location", a + 100, Vector((-2.4, -1.2, 1.9)))
key(leaf, "location", b, Vector((-3.2, 0.3, 1.6)))
key(leaf, "rotation_euler", a, (0, 0, 0)); key(leaf, "rotation_euler", b, (math.radians(540), math.radians(200), math.radians(300)))
move(c, t, a, b, (1.6, -1.4, 0.5), (-1.6, -2.4, 0.7), (-0.6, -2.7, 0.8), (-3.2, 0, 1.4))
marker("05", c)

# ---- 06 the steam: slow macro push-in on the wax pot (the leaf has landed beside it)
a, b = START["06"]
c, t = camera("CAM_06_steam", lens=50)
plane("K_leaf_landed", K + Vector((1.62, 2.95, 0.905)), 0.12, 0.08, M["leaf"])
move(c, t, a, b, K + Vector((0.6, 1.6, 1.65)), K + Vector((1.35, 2.35, 1.32)), K + Vector((1.9, 3.1, 1.0)), K + Vector((1.9, 3.1, 1.02)))
marker("06", c)

# ---- 07 the pink dot: static, off-centre, the table with Yoko on it and Snow underneath
a, b = START["07"]
c, t = camera("CAM_07_paint", lens=40)
make_yoko("Yoko_table", tuple(K + Vector((-1.45, 2.05, 0.77))))
snow_k = make_snow("Snow_under_table", tuple(K + Vector((-1.0, 2.0, -0.25))), sitting=False)
for dx in (-0.25, 0, 0.25): cyl("K_paint_pot", K + Vector((-1.0 + dx, 1.85, 0.83)), 0.06, 0.11, M["potdots"], v=12)
box("K_hands_paint", K + Vector((-0.95, 1.55, 0.86)), (0.45, 0.12, 0.08), M["sweater"])
move(c, t, a, b, K + Vector((-2.35, 0.55, 1.45)), K + Vector((-2.3, 0.6, 1.42)), K + Vector((-1.05, 2.05, 0.82)), K + Vector((-1.05, 2.05, 0.82)))
marker("07", c)

# ---- 08 the pour: one long take, no cut; the pouring pot tilts over the board
a, b = START["08"]
c, t = camera("CAM_08_pour", lens=45)
pour = cyl("K_pouring_pot", K + Vector((-0.12, 0.35, 0.85)), 0.11, 0.14, M["steel"])
key(pour, "rotation_euler", a, (0, 0, 0)); key(pour, "rotation_euler", a + 40, (0, math.radians(55), 0)); key(pour, "rotation_euler", b - 30, (0, math.radians(70), 0)); key(pour, "rotation_euler", b, (0, math.radians(20), 0))
stream = cyl("K_wax_stream", K + Vector((-0.18, 0.35, 0.7)), 0.008, 0.18, M["wax"], v=6)
key(stream, "scale", a, (1, 1, 0.01)); key(stream, "scale", a + 40, (1, 1, 1)); key(stream, "scale", b - 30, (1, 1, 1)); key(stream, "scale", b - 10, (1, 1, 0.01))
make_snow("Snow_watching", tuple(K + Vector((0.15, 1.6, 0.0))), sitting=True).rotation_euler.z = math.radians(-95)
make_yoko("Yoko_on_seat", tuple(K + Vector((0.6, 0.35, 0.47))))
move(c, t, a, b, K + Vector((-1.05, 1.35, 0.98)), K + Vector((-0.98, 1.28, 0.95)), K + Vector((-0.05, 0.35, 0.58)), K + Vector((-0.05, 0.35, 0.58)))
marker("08", c)

# ---- 09 time passing: same angle, the light sweeps across (workbench light direction), evening falls
a, b = START["09"]
c, t = camera("CAM_09_time", lens=45)
move(c, t, a, b, K + Vector((-1.05, 1.35, 0.98)), K + Vector((-1.05, 1.35, 0.98)), K + Vector((-0.05, 0.35, 0.58)), K + Vector((-0.05, 0.35, 0.58)))
beam = plane("K_sunbeam", K + Vector((0.9, 0.5, 0.505)), 0.35, 0.9, mat("sunbeam", (1.0, 0.85, 0.5)), rot=(0, 0, math.radians(25)))
key(beam, "location", 1, K + Vector((5, 0.5, -5))); key(beam, "location", a - 1, K + Vector((5, 0.5, -5)))
key(beam, "location", a, K + Vector((0.9, 0.42, 0.505))); key(beam, "location", b, K + Vector((-0.9, 0.42, 0.505)))
key(beam, "location", b + 1, K + Vector((5, 0.5, -5)))
marker("09", c)

# ---- 10 the first flame: slow push-in that stops on the flame (Hitchcock's rule: the small flame owns the frame)
a, b = START["10"]
c, t = camera("CAM_10_flame", lens=50)
cyl("K_first_candle", K + Vector((-1.2, 2.0, 0.83)), 0.07, 0.12, M["potdots"])
flame10 = ball("K_first_flame", K + Vector((-1.2, 2.0, 0.93)), 0.025, M["flame"])
key(flame10, "scale", a, (0.01, 0.01, 0.01)); key(flame10, "scale", a + 50, (0.01, 0.01, 0.01)); key(flame10, "scale", a + 62, (1.4, 1.4, 2.0)); key(flame10, "scale", b, (1, 1, 1.5))
move(c, t, a, b, K + Vector((-1.2, 0.35, 1.25)), K + Vector((-1.2, 1.35, 1.0)), K + Vector((-1.2, 2.0, 0.9)), K + Vector((-1.2, 2.0, 0.92)))
marker("10", c)

# ---- 11 the light climbs: steadicam behind her up the stairs and into the pine attic
a, b = START["11"]
c, t = camera("CAM_11_stairs", lens=28)
sonia_s = make_sonia("Sonia_stairs", tuple(S + Vector((0, 0.3, 0.2))))
candle_s = ball("St_candle_glow", S + Vector((0.18, 0.55, 1.3)), 0.06, M["flame"]); bpy.context.view_layer.update(); candle_s.parent = sonia_s; candle_s.matrix_parent_inverse = sonia_s.matrix_world.inverted()
key(sonia_s, "location", a, S + Vector((0, 0.3, 0.22))); key(sonia_s, "location", a + int((b - a) * 0.7), ATTIC_TOP + Vector((0, 0.3, 0))); key(sonia_s, "location", b, ATTIC_TOP + Vector((0, 3.5, 0)))
move(c, t, a, b, S + Vector((0, -1.6, 1.6)), ATTIC_TOP + Vector((0, 0.6, 1.6)), S + Vector((0, 1.5, 1.6)), ATTIC_TOP + Vector((0, 6.5, 1.1)), mid=(0.65, ATTIC_TOP + Vector((0, -1.4, 1.5)), ATTIC_TOP + Vector((0, 2.5, 1.4))))
marker("11", c)

# ---- 12 the balcony at night: the three of them from behind, crane rises and pulls back, the village lights answer
a, b = START["12"]
c, t = camera("CAM_12_balcony", lens=30)
make_sonia("Sonia_balcony", (0.0, -1.05, 6.31))
make_snow("Snow_balcony", (-0.65, -1.0, 6.31), sitting=True).rotation_euler.z = math.radians(-90)
make_yoko("Yoko_balcony", (0.95, -1.55, 7.2)).rotation_euler.z = math.radians(-90)
ball("Balcony_candle", (0.55, -1.56, 7.25), 0.06, M["flame"])
for i, L in enumerate(VILLAGE_LIGHTS):  # the village lights switch on one by one
    fr = a + 10 + i * 3
    key(L, "scale", 1, (1, 1, 1)); key(L, "scale", a, (0.01, 0.01, 0.01)); key(L, "scale", fr, (0.01, 0.01, 0.01)); key(L, "scale", fr + 4, (1.6, 1.6, 1.6))
move(c, t, a, b, (0.25, -0.3, 7.75), (0.6, 2.5, 16.5), (0, -12, 6.6), (0, -62, -16), mid=(0.45, (0.3, 0.4, 11.0), (0, -30, 2)))
marker("12", c)

# ---- 13 winter: snow covers everything, the camera pulls back until the house is a small light among the firs again
a, b = START["13"]
c, t = camera("CAM_13_winter", lens=35)
winter = mat("snow_cover", (0.92, 0.94, 0.98))
for mname, snowy in (("ground_forest", (0.92, 0.94, 0.98)), ("roof_dark_brown", (0.90, 0.92, 0.96)), ("terrace_red_deck", (0.85, 0.86, 0.90)), ("village_red_roof", (0.92, 0.93, 0.97))):
    m_ = bpy.data.materials[mname]; orig = tuple(m_.diffuse_color)
    m_.keyframe_insert("diffuse_color", frame=a - 1)
    m_.diffuse_color = (*snowy, 1); m_.keyframe_insert("diffuse_color", frame=a)
    m_.diffuse_color = orig
snow_w = make_snow("Snow_winter", (-2.0, -1.8, 0.0)); snow_w.rotation_euler.z = math.radians(20)
for i, fr in enumerate(range(a, b, 18)):
    key(snow_w, "location", fr, Vector((-2.0 + i * 0.5, -1.8 - 0.2 * (i % 2), 0.0)))
    key(snow_w, "location", fr + 9, Vector((-1.75 + i * 0.5, -1.9, 0.45)))
for ch in [snow_w] + list(snow_w.children):
    ch.hide_render = True; ch.keyframe_insert("hide_render", frame=1); ch.hide_render = False; ch.keyframe_insert("hide_render", frame=a)
make_yoko("Yoko_window", (-3.2, -0.25, 1.05)).rotation_euler.z = math.radians(-90)
move(c, t, a, b, (1.5, -8.5, 2.6), (14, -48, 26), (-1, -1, 1.5), (0, 8, 6))
marker("13", c)


# ================================================================ NEW CANDLE SHOTS (cinematic additions)
def flicker(o, a, b, base=(1, 1, 1.5), amt=0.25, step=3):
    rnd = random.Random(a)
    for fr in range(a, b + 1, step):
        k = 1 + rnd.uniform(-amt, amt)
        key(o, "scale", fr, (base[0] * (2 - k) ** 0.5, base[1] * (2 - k) ** 0.5, base[2] * k))

def camera_free(name, lens=35):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_start = 0.01; cd.clip_end = 2000
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); CAMS.append(c); return c

def orbit_rig(name, centre, radius, height, lens, a, b, ang0, ang1, look=(0, 0, 0)):
    """Arc shot: camera on a pivot that rotates ang0 -> ang1 (degrees) around centre, always looking at centre+look."""
    pv = empty(name + "_pivot", centre)
    c, t = camera(name, lens=lens)
    c.parent = pv; c.location = (radius, 0, height)
    t.location = Vector(centre) + Vector(look)
    key(pv, "rotation_euler", a, (0, 0, math.radians(ang0))); key(pv, "rotation_euler", b, (0, 0, math.radians(ang1)))
    return c

# ---- 07b the wick: extreme close-up, rack focus from the wick to Yoko behind
a, b = START["07b"]
c, t = camera("CAM_07b_wick", lens=85)
wpot = cyl("K_wick_pot", K + Vector((-0.6, 1.75, 0.83)), 0.06, 0.11, M["potdots"], v=16)
wick = cyl("K_wick", K + Vector((-0.6, 1.75, 0.92)), 0.003, 0.09, M["white"], v=6)
hand_w = box("K_hand_wick", K + Vector((-0.6, 1.70, 0.99)), (0.05, 0.05, 0.05), M["skin"])
key(hand_w, "location", a, K + Vector((-0.6, 1.70, 1.05))); key(hand_w, "location", a + 40, K + Vector((-0.6, 1.73, 0.985))); key(hand_w, "location", b, K + Vector((-0.55, 1.6, 1.1)))
move(c, t, a, b, K + Vector((-0.75, 1.35, 0.94)), K + Vector((-0.72, 1.38, 0.93)), K + Vector((-0.6, 1.75, 0.92)), K + Vector((-0.6, 1.75, 0.92)))
c.data.dof.use_dof = True; c.data.dof.aperture_fstop = 1.4
c.data.dof.focus_distance = 0.42; c.data.dof.keyframe_insert("focus_distance", frame=a + 50)
c.data.dof.focus_distance = 1.0; c.data.dof.keyframe_insert("focus_distance", frame=b - 10)
yw = make_yoko("Yoko_behind_wick", tuple(K + Vector((-0.62, 2.45, 0.77)))); yw.rotation_euler.z = math.radians(-100)
marker("07b", c)

# wax filling the three pots on the board during 08 / 08b / 08c
fills = []
for dx in (-0.2, 0.0, 0.2):
    w = cyl("K_wax_fill", K + Vector((dx, 0.35, 0.503)), 0.052, 0.1, M["wax"], v=16); fills.append(w)
    key(w, "scale", 1, (1, 1, 0.02)); key(w, "location", 1, K + Vector((dx, 0.35, 0.503)))
a8 = START["08"][0]; b8c = START["08c"][1]
for i, w in enumerate(fills):
    f0 = a8 + 30 + i * 40; f1 = min(b8c - 10, f0 + 150)
    key(w, "scale", f0, (1, 1, 0.02)); key(w, "location", f0, w.location.copy())
    key(w, "scale", f1, (1, 1, 0.9)); key(w, "location", f1, K + Vector((w.location.x - K.x, 0.35, 0.548)))

# ---- 08b arc 180°: the camera circles the board during the pour, from the left side through the room to the right side
a, b = START["08b"]
c = orbit_rig("CAM_08b_arc180", K + Vector((0, 0.35, 0.5)), 0.85, 0.42, 35, a, b, 180, 0, look=(0, 0, 0.08))
marker("08b", c)

for o_ in (pour, stream):
    o_.hide_render = False; o_.keyframe_insert("hide_render", frame=1)
    o_.hide_render = True; o_.keyframe_insert("hide_render", frame=START["08c"][0])
    o_.hide_render = False; o_.keyframe_insert("hide_render", frame=START["08c"][1] + 1)
# ---- 08c straight down: top shot above the three pots, slowly turning 90° and descending
a, b = START["08c"]
c = camera_free("CAM_08c_top", lens=40)
key(c, "location", a, K + Vector((0, 0.35, 1.9))); key(c, "location", b, K + Vector((0, 0.35, 1.35)))
key(c, "rotation_euler", a, (0, 0, math.radians(0))); key(c, "rotation_euler", b, (0, 0, math.radians(90)))
marker("08c", c)

# ---- 09b the row of candles: lateral slider (dolly) along a shelf full of finished candles, foreground parallax
a, b = START["09b"]
c, t = camera("CAM_09b_slider", lens=50)
box("K_shelf", K + Vector((-2.3, 2.0, 1.15)), (0.3, 3.6, 0.04), M["wood"])
cols = ["potdots", "melon", "bluepot", "terracotta", "potdots", "bluepot", "melon", "terracotta", "potdots", "melon", "bluepot", "potdots"]
for i, cn in enumerate(cols):
    y = 0.4 + i * 0.28
    cyl("K_shelf_pot", K + Vector((-2.3, y, 1.23)), 0.06, 0.12, M[cn], v=14)
    cyl("K_shelf_wax", K + Vector((-2.3, y, 1.29)), 0.052, 0.005, M["potdots"], v=14)
for y in (0.9, 1.7, 2.5):  # out-of-focus foreground pots on the table edge for parallax
    cyl("K_fg_pot", K + Vector((-1.75, y, 0.83)), 0.06, 0.11, M["terracotta"], v=12)
move(c, t, a, b, K + Vector((-1.45, 0.3, 1.3)), K + Vector((-1.45, 3.3, 1.3)), K + Vector((-2.3, 0.7, 1.22)), K + Vector((-2.3, 3.7, 1.22)))
marker("09b", c)

# ---- flame flicker on the first candle (shot 10)
a10, b10 = START["10"]
flicker(flame10, a10 + 64, START["10b"][1], base=(1, 1, 1.5))

# ---- 10b dolly zoom (Vertigo): the camera pulls back while zooming in; the flame keeps its size, the kitchen stretches
a, b = START["10b"]
c, t = camera("CAM_10b_dollyzoom", lens=24)
move(c, t, a, b, K + Vector((-1.2, 1.45, 1.0)), K + Vector((-1.2, 0.25, 1.06)), K + Vector((-1.2, 2.0, 0.93)), K + Vector((-1.2, 2.0, 0.93)))
c.data.lens = 24; c.data.keyframe_insert("lens", frame=a); c.data.lens = 74; c.data.keyframe_insert("lens", frame=b)
marker("10b", c)

# ---- 10c burning, arc 180°: night, one pillar candle melting down; low camera circles half way round
B = Vector((0, 0, -2000))
plane("B_table", B, 4, 4, M["darktable"])
plane("B_window_night", B + Vector((0, 1.6, 0.8)), 3, 1.6, M["night"], rot=(math.radians(90), 0, 0))
for x in (-1.0, -0.5, 0.2, 0.8):
    cone("B_far_fir", B + Vector((x, 1.7, 0.6)), 0.18, 0.9, M["fir"])
base = empty("B_candle_base", B)
pillar = cyl("B_pillar", B + Vector((0, 0, 0.125)), 0.08, 0.25, M["potdots"], v=24)
pool = cyl("B_wax_pool", B + Vector((0, 0, 0.252)), 0.065, 0.006, M["wax"], v=24)
parent([pillar, pool], base)
top = empty("B_flame_anchor", B + Vector((0, 0, 0.25)))
flameB = ball("B_flame", B + Vector((0, 0, 0.29)), 0.02, M["flame"]); parent([flameB], top)
a, b = START["10c"]; e = START["10d"][1]
key(base, "scale", a, (1, 1, 1)); key(base, "scale", e, (1, 1, 0.72))
key(top, "location", a, B + Vector((0, 0, 0.25))); key(top, "location", e, B + Vector((0, 0, 0.18)))
flicker(flameB, a, e, base=(1, 1, 1.6), amt=0.3, step=2)
for i, (dx, dy) in enumerate(((0.08, 0.0), (-0.05, 0.065), (0.02, -0.08))):  # wax drips appearing
    d = ball("B_drip", B + Vector((dx, dy, 0.2)), 0.012, M["potdots"], seg=6)
    fr = a + 40 + i * 50
    key(d, "scale", 1, (0.01, 0.01, 0.01)); key(d, "scale", fr, (0.01, 0.01, 0.01)); key(d, "scale", fr + 30, (1, 1, 3))
    key(d, "location", fr, B + Vector((dx, dy, 0.2))); key(d, "location", fr + 30, B + Vector((dx, dy, 0.14)))
c = orbit_rig("CAM_10c_burn_arc180", B, 0.55, 0.12, 50, a, b, -90, 90, look=(0, 0, 0.2))
marker("10c", c)

# ---- 10d into the flame: push in until the flame fills the frame (light carries us to the stairs)
a, b = START["10d"]
c, t = camera("CAM_10d_into_flame", lens=50)
move(c, t, a, b, B + Vector((0, -0.45, 0.24)), B + Vector((0, -0.035, 0.205)), B + Vector((0, 0, 0.21)), B + Vector((0, 0, 0.215)))
marker("10d", c)

# constant interpolation for everything that should jump between shots (visibility, colours)
def make_constant(idblock, paths):
    ad = idblock.animation_data
    if not ad or not ad.action: return
    for fc in _fcurves(ad.action):
        if fc.data_path in paths:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

def _fcurves(action):
    try:
        return list(action.fcurves)
    except Exception:
        out = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags: out.extend(bag.fcurves)
        return out

make_constant(world, {"color"})
for m_ in bpy.data.materials: make_constant(m_, {"diffuse_color"})
for o_ in bpy.data.objects: make_constant(o_, {"hide_render", "scale"} if o_.name.startswith(("Snow_", "Village_window")) else {"hide_render"})

sc.camera = CAMS[0]
out = os.environ.get("PREVIZ_OUT") or (sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else None)
if out:
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print("SAVED", out, "frames", sc.frame_end)
