"""Where every piece of the door goes. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Plank door'
from live import Live, control, frame, least, number


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK = (0, -1, 0)
WALL = control('Wall thickness', 'D', .13, .10, .60); WIDE = control('Width', 'W', .86, .55, 1.4, tip='The opening inside the frame'); HIGH = control('Height', 'H', 1.90, 1.5, 2.8, tip='The opening inside the frame'); OPEN = control('Open', 'A', 0., 0., math.radians(110), 'ANGLE', 'Swings the door into the room')   # zero is the top of the threshold
PLANKS, PLANK, BATTEN = 4, .028, .024   # how many boards, and how thick they and the battens are
GAP = .004
FACE = -WALL / 2 + .002        # the room side of the boards. The door opens into the room, towards -Y
FRONT, BATTENS = FACE + PLANK, FACE - BATTEN   # the outside of the boards, and the room side of the battens
HEIGHTS = (.26, 1.055, HIGH - .28)   # the middle of each batten
STRAP, STRAP_T, PIN = WIDE * .605, .0045, .011   # hinge length, thickness and pin width
AXIS = (-WIDE / 2 - .013, BATTENS - PIN * .535 - STRAP_T)   # the middle of the hinge pins, seen from above
MOVING = [('leaf', frame(X, Y, (*AXIS, 0)), [('ROTATION', 'z', -math.radians(110), 0.)], 'rotation_euler', 2, -OPEN)]   # turn this to open the door
MATERIALS = {'wood-pine-aged/Aged pine': ['Indoor pine', 'Indoor pine end grain', 'Weathered pine', 'Weathered pine end grain', 'Half-weathered pine', 'Half-weathered pine end grain'], 'wood-oak/Oak wood': ['Oak', 'Oak end grain'], 'forged-iron/Forged iron': ['Forged iron']}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'metal-strap/Metal strap': ['Metal strap'], 'metal-bar/Metal bar': ['Metal bar'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'metal-latch/Metal latch': ['Metal latch'], 'metal-lock/Metal lock': ['Metal lock', 'Keyhole cutter']}


def own_groups(): return (weather_side(),)


def weather_side():
    """Weather side: marks the part of a piece that stands outdoors, measured across the wall, so one piece of wood can be grey outside and brown inside."""
    import bpy
    g = bpy.data.node_groups.new('Weather side', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N, L = g.nodes.new, g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Assembly', in_out='INPUT', socket_type='NodeSocketObject')
    for n, v, tip in (('Start', 0., 'How far across the wall the weather reaches. The street is towards +Y'), ('Fade', .006, 'How gradually it begins')): s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = v; s.subtype = 'DISTANCE'; s.description = tip
    i = N('NodeGroupInput').outputs; o = N('GeometryNodeObjectInfo'); o.transform_space = 'RELATIVE'; L(i['Assembly'], o.inputs['Object']); inv = N('FunctionNodeInvertMatrix'); L(o.outputs['Transform'], inv.inputs[0]); tp = N('FunctionNodeTransformPoint'); L(N('GeometryNodeInputPosition').outputs[0], tp.inputs[0]); L(inv.outputs[0], tp.inputs[1]); sp = N('ShaderNodeSeparateXYZ'); L(tp.outputs[0], sp.inputs[0])
    end = N('ShaderNodeMath'); L(i['Start'], end.inputs[0]); L(i['Fade'], end.inputs[1]); r = N('ShaderNodeMapRange'); L(sp.outputs[1], r.inputs[0]); L(i['Start'], r.inputs[1]); L(end.outputs[0], r.inputs[2]); st = N('GeometryNodeStoreNamedAttribute'); st.data_type = 'FLOAT'; st.domain = 'POINT'; st.inputs['Name'].default_value = 'weather'; L(i['Geometry'], st.inputs['Geometry']); L(r.outputs[0], next(s for s in st.inputs if s.name == 'Value' and s.enabled)); L(st.outputs[0], N('NodeGroupOutput').inputs[0]); return g


def outdoors(piece, start): piece['then'] = [('Weather side', dict(Assembly='ASSEMBLY', Start=start))]; return piece


def board(name, length, width, thick, x, y, at, seed, wood='Indoor pine', on=None, detail=None, **k):   # length runs along x, and width along y
    return dict(name=name, group='Wooden board', set=dict(dict(Length=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0022, Edge_wear=.55, Tool_marks=.6, Warp=.08), **k), mat={'Wood': wood, 'End grain': wood + ' end grain'}, at=frame(x, y, at), on=on, detail=detail)


def iron(name, group, x, y, at, on='leaf', **k): return dict(name=name, group=group, set=k, mat={'Material' if group == 'Keyhole cutter' else 'Metal': 'Oak' if group == 'Keyhole cutter' else 'Forged iron'}, at=frame(x, y, at), on=on)


def pieces():
    R = random.Random(5); w, h, d = WIDE / 2, HIGH, WALL / 2; T = .038; out = []; lw = (WIDE - 2 * GAP) / PLANKS; keyhole = (w - .072, .74)
    for i in range(PLANKS): b = board(f'board {i + 1}', h - .012, lw - .0015, PLANK, (0, 0, 1 if i < 2 else -1), X, (-w + GAP + lw * (i + .5), FACE + PLANK / 2, h / 2 + .002), 20 + i % 2, 'Oak', 'leaf', Edge_wear=.6, Knocks=.5, Cracks=.45); b.update(cut=['keyhole cutter']) if abs(b['at'].live[0] - keyhole[0]) < lw / 2 else None; out.append(b)
    for i, z in enumerate(HEIGHTS):
        out.append(board(f'batten {i + 1}', WIDE - .06, .135, BATTEN, (1 - i % 2 * 2, 0, 0), Z, (0, FACE - BATTEN / 2, z), 30, 'Oak', 'leaf', Edge_radius=.005, Edge_wear=.7)); n = 0
        for p in range(PLANKS):
            for q in (-1, 1):   # driven from outside, and bent over inside
                n += 1; x = -w + GAP + lw * (p + .5) + q * lw * .27 + R.uniform(-.006, .006); a = R.uniform(0, 6.28); out.append(iron(f'nail {i * PLANKS * 2 + n}', 'Metal fastener', (math.cos(a), 0, math.sin(a)), (math.sin(a), 0, -math.cos(a)), (x, FRONT, z + q * .036 + R.uniform(-.004, .004)), Length=PLANK + BATTEN - .0005, End_2='Clenched', Size_2=.014, Size_1=.013, Seed=n % 5 + 1))
    for i, z in ((1, HEIGHTS[0]), (2, HEIGHTS[2])):
        mid = AXIS[0] + STRAP / 2; margin = .075; out.append(iron(f'hinge strap {i}', 'Metal strap', X, Z, (mid, BATTENS, z), Length=STRAP, Width=.042, Thickness=STRAP_T, End_1='Rolled', End_2='Leaf', Tip_length=.07, Holes_in_the_middle=0, Pin_width=PIN, Seed=i))
        for j in range(4): out.append(iron(f'hinge {i} nail {j + 1}', 'Metal fastener', X, Z, (mid - STRAP / 2 + margin + j * (STRAP - 2 * margin) / 3, BATTENS - STRAP_T, z), Length=.04, Size_1=.015, Seed=j + 1))
        out.append(iron(f'hinge {i} pin', 'Metal bar', Z, X, (*AXIS, z - .004), None, Shape='Straight', Length=.066, Bar_width=PIN - .0012, End_1='Cut', End_2='Rounded', Seed=i)); out.append(iron(f'hinge {i} spike', 'Metal bar', Y, X, (AXIS[0], AXIS[1] + .046, z - .0285), None, Shape='Straight', Length=.10, Bar_width=.0125, Section='Square', End_1='Rounded', End_2='Point', Point_length=.03, Seed=i + 4))
    # the latch: the handle is outside, and its press goes through the door to lift the bar
    bar = HEIGHTS[1] + .004; hx = w - .072; hz = bar - .0105 - .0032 - .083; top = .115 - .017
    out.append(iron('latch handle', 'Metal latch', (-1, 0, 0), Z, (hx, FRONT, hz), Part='Handle')); out.append(iron('latch press', 'Metal latch', (-1, 0, 0), Z, (hx, FRONT, hz + .083), Part='Thumb press', Door_thickness=PLANK + BATTEN)); out[-1]['set']['Bar_height'] = .021
    for i, z in enumerate((-top, top)): out.append(iron(f'latch handle nail {i + 1}', 'Metal fastener', X, (0, 0, -1), (hx - (.0095 if i else 0), FRONT + .0030, hz + z - (.006 if i else 0)), Length=.026, Shaft_width=.003, Size_1=.0085, Height_1=.003, Seed=i + 2))
    px = w + .017 - .245; out.append(iron('latch bar', 'Metal latch', X, Z, (px, BATTENS, bar), Part='Bar', Bar_length=.245)); out.append(iron('latch bar pin', 'Metal fastener', X, Z, (px, BATTENS - .0068, bar), Length=.034, Shaft_width=.005, Size_1=.014)); out.append(iron('latch keeper', 'Metal latch', X, Z, (hx + .030, BATTENS, bar), Part='Keeper')); out.append(iron('latch catch', 'Metal latch', X, Z, (w + .012, BATTENS, bar - .0016), None, Part='Catch'))
    k = dict(Keyhole_width=.011, Keyhole_height=.026, Slot_width=.005); out.append(iron('lock plate', 'Metal lock', (-1, 0, 0), Z, (keyhole[0], FRONT, keyhole[1]), Outline='Rounded', Height=.12, Width=.06, Cover_swing=.35, **k)); out.append(iron('keyhole cutter', 'Keyhole cutter', (-1, 0, 0), Z, (keyhole[0], FRONT, keyhole[1]), Depth=.12, **k))
    # the frame
    for s, n in ((-1, 'left'), (1, 'right')):
        out.append(outdoors(board(f'{n} side of the frame', h + .004, WALL, T, (0, 0, -s), Y, (s * (w + T / 2), 0, h / 2), 11, 'Half-weathered pine', detail='Standard'), FRONT)); out.append(board(f'{n} stop', h - .001, .030, .014, (0, 0, -s), Y, (s * (w - .007), FRONT + .0025 + .015, h / 2), 21, 'Weathered pine', detail='Standard')); out.append(board(f'{n} inside trim', h + .010, .095, .019, (0, 0, -s), (s, 0, 0), (s * (w + .003 + .0475), -d - .0095, h / 2 + .005), 31, Edge_radius=.003)); out.append(board(f'{n} outside trim', h + .010, .095, .019, (0, 0, s), (-s, 0, 0), (s * (w + .006 + .0475), d + .0095, h / 2 + .005), 31, 'Weathered pine', Edge_radius=.003))
    out.append(outdoors(board('top of the frame', WIDE + 2 * T, WALL, T, X, Y, (0, 0, h + T / 2 + .002), 15, 'Half-weathered pine', detail='Standard'), FRONT)); out.append(board('top stop', WIDE - .029, .030, .014, X, Y, (0, FRONT + .0175, h - .006), 25, 'Weathered pine', detail='Standard')); out.append(board('top inside trim', WIDE + .24, .105, .022, X, Z, (0, -d - .011, h + .0105 + .0525), 35, Edge_radius=.003)); out.append(board('top outside trim', WIDE + .24, .105, .022, X, Z, (0, d + .011, h + .0105 + .0525), 35, 'Weathered pine', Edge_radius=.003))
    out.append(board('threshold', WIDE + .02, WALL + .06, .040, X, Y, (0, .012, -.0215), 55, 'Oak', Edge_radius=.007, Edge_wear=.95, Knocks=.6)); return out
