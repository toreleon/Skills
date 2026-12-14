"""A procedural bell insert. Start in a clean background Blender session only."""
from pathlib import Path
import sys
import math
import random
import json
import bpy
from mathutils import Vector
from math import pi, tau, sin, cos, asin

base = Path(__file__).resolve().parents[2]
for d in (base / 'skills').glob('blender-*/scripts'):
    sys.path.insert(0, str(d))
from ink import paint
import swing
import layout
import framing
import arm

if not bpy.app.background or bpy.data.filepath or '--' not in sys.argv:
    raise RuntimeError('Use blender --background --factory-startup --python-exit-code 1 --python build.py -- NEW_DIR')
out = Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True, exist_ok=False)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 6
sc.cycles.max_bounces = 0
sc.cycles.use_denoising = False
sc.view_settings.view_transform = 'Standard'
sc.render.fps = 24
sc.frame_start, sc.frame_end = 1, 96
sc.render.resolution_x, sc.render.resolution_y = 960, 540
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGB'
sc.render.filepath = '//frames/'
sc.unit_settings.system = 'METRIC'
rng = random.Random(31)
frames = range(1, 97)
power = swing.Swing(stop=asin(.55/1.32))
for f, name in [(1,'Rest'), (18,'Load'), (36,'Strike'), (50,'Release'), (88,'Settle')]:
    sc.timeline_markers.new(name, frame=f)


def palette(name, *colors, **options):
    return paint(name, [(i/(len(colors)-1), col) for i, col in enumerate(colors)], **options)


def group(name):
    global collection
    collection = bpy.data.collections.new(name)
    sc.collection.children.link(collection)


def put(name, data, xyz, parent=None, mat=None):
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.parent = parent
    obj.location = xyz
    if mat:
        data.materials.append(mat)
    return obj


def mesh(name, verts, faces, mat, xyz=(0,0,0), parent=None, smooth=False):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    if smooth:
        data.polygons.foreach_set('use_smooth', [True]*len(faces))
    return put(name, data, xyz, parent, mat)


def lathe(name, profile, mat, xyz=(0,0,0), parent=None, n=64):
    vertices = [(r*cos(i*tau/n), r*sin(i*tau/n), z) for r,z in profile for i in range(n)]
    faces = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i)
             for j in range(len(profile)-1) for i in range(n)]
    return mesh(name, vertices, faces, mat, xyz, parent, True)


def egg(name, xyz, scale, mat, parent=None, n=24):
    o = lathe(name, [(max(.0001,sin(i*pi/16)), -cos(i*pi/16)) for i in range(17)],
              mat, xyz, parent, n)
    o.scale = scale
    return o


def ring(name, xyz, r, diameter, mat, parent=None, vertical=False):
    o = lathe(name, [(r+diameter*cos(i*tau/10), diameter*sin(i*tau/10))
                     for i in range(11)], mat, xyz, parent)
    if vertical:
        o.rotation_euler.x = pi/2
    return o


def line(name, pts, width, mat, parent=None):
    crv = bpy.data.curves.new(name, 'CURVE')
    crv.dimensions = '3D'
    crv.bevel_depth = width
    crv.bevel_resolution = 1
    sp = crv.splines.new('POLY')
    sp.points.add(len(pts)-1)
    for v, p in zip(sp.points, pts):
        v.co = (*p, 1.)
    return put(name, crv, (0,0,0), parent, mat)


def cube(name, xyz, size, mat, parent=None):
    verts = [(x*size[0]/2, y*size[1]/2, z*size[2]/2)
             for z in (-1,1) for y in (-1,1) for x in (-1,1)]
    return mesh(name, verts, [(0,2,3,1), (4,5,7,6), (0,1,5,4), (1,3,7,5),
                             (3,2,6,7), (2,0,4,6)], mat, xyz, parent)


def key(o, f, *props):
    for prop in props:
        o.keyframe_insert(data_path=prop, frame=f)


bronze = palette('Aged bronze', '06141b','17343a','234144','392b1e','906435','ffda8b',
                 direction=(.91,-.06,.44), grain=.48)
gold = palette('Chased brass','2c201b','836036','533019','ac7d43','f5c888','ffe6a3')
red = palette('Vermilion silk','290f1b','6d181b','ba3526','fe8043')
hemp = palette('Hemp','0e1318','574127','b3945e','ecc787')
shade = palette('Ink','06111a','102531')
wood = palette('Old oak','080f15','332522','71442b',grain=.72,scale=9.)
skin = palette('Hand','481e1c','97442b','ce7547','f9b976','ffe6aa',grain=.09)
cloth = palette('An raincoat','4e271a','9e4e1a','e49521','ffcf65',grain=.32)
group('Bell')
body = put('BellRoot', None, (0,0,0))
profile = [(.72,0),(.825,0),(.84,.04),(.83,.08),(.77,.16),(.70,.28),
           (.63,.51),(.596,.82),(.59,1.03),(.565,1.14),(.50,1.21),(.29,1.30),
           (.10,1.34),(.001,1.35),(.001,1.25),(.43,1.16),(.50,1.04),(.52,.81),
           (.56,.50),(.63,.26),(.69,.18),(.70,.14),(.70,.10),(.72,.04),(.72,0)]
lathe('BellShell',profile,bronze,parent=body,n=96)
for z,r,w in [(.023,.832,.018),(.085,.822,.014),(.19,.76,.014),(.28,.70,.019),
              (.32,.689,.009),(.84,.60,.009),(.90,.598,.019),(1.05,.59,.013),(1.15,.568,.021)]:
    ring('Rim',(0,0,z),r,w,gold,body)
for i in range(12):
    a = tau*i/12
    egg('Rivet',(.595*sin(a),-.595*cos(a),.977),(.036,)*3,gold,body,n=12)
    def surface(x,z):
        r = .631 - (z-.54)*.22 + (z-.54)**2*.38
        return r*sin(a+x), -r*cos(a+x), z
    for side in [-1,1]:
        pts = [surface(side*(.09*sin(t*pi)+.006),.38+.38*t) for t in [j/20 for j in range(21)]]
        line('Lotus',pts,.009,gold,body)
        pts = [surface(side*(.22*t+.044*sin(t*tau)),.37+.23*t+.025*sin(t*pi)) for t in [j/20 for j in range(21)]]
        line('Leaf',pts,.009,gold,body)
    egg('Seed',surface(0,.535),(.033,.034,.072),gold,body,n=12)
ring('Bail',(0,0,1.45),.139,.055,bronze,body,True)
pivot = put('Pivot',None,(0,0,1.32),body)
line('Rod',[(0,0,0),(0,0,-1.6)],.044,bronze,pivot)
egg('Striker',(0,0,-1.32),(.15,)*3,gold,pivot)
egg('Finial',(0,0,-1.54),(.082,.082,.10),bronze,pivot)
ring('Eye',(0,0,-1.70),.103,.023,gold,pivot,True)
# Rope follows a point on the lower arc of the eye. Its local axis hangs down.
cord = put('LineTop',None,(0,0,-1.803),pivot)
for k in range(3):
    pts = [(.023*sin(i*.34+k*tau/3),.023*cos(i*.34+k*tau/3),-.012*i) for i in range(164)]
    line('Braid',pts,.025,hemp,cord)
line('Loop',[(0,.065*sin(tau*i/40),-.075+.11*cos(tau*i/40)) for i in range(41)],.022,hemp,cord)
for i in range(9):
    ring('Binding',(0,0,-.12-i*.015),.058,.012,red,cord)
line('Tag',[(.043,0,-.2),(.10,-.01,-.34),(.09,-.035,-.46)],.017,red,cord)
group('Quay')
cube('Support',(0,0,1.78),(10,.37,.38),wood)
for i in range(28):
    z = 1.61+rng.random()*.32
    x = rng.uniform(-4,2)
    line('Grain',[(x,-.19,z),(x+.68,-.19,z+rng.random()*.035)],.006,shade)
for x in [-.088,.088]:
    cube('Strap',(x,0,1.71),(.081,.406,.48),bronze)
    egg('Pin',(x,-.213,1.68),(.026,)*3,gold)
for x in [-1.48,-1.39,-1.32]:
    cube('Tie',(x,0,1.78),(.072,.414,.42),red)
for j in range(2):
    vs = []
    for i in range(17):
        u=i/16
        x=-1.41-u*(.45+j*.51)+.11*sin(u*8)
        z=1.62-u*(1.25-.42*j)
        vs.extend([(x-.06,-.22,z),(x+.055,-.25,z+.09*sin(u*7))])
    mesh('Ribbon',vs,[(i,i+1,i+3,i+2) for i in range(0,32,2)],red)
group('River')
sky = palette('Midnight','609192','498181','24576a','102d42','071b30',axis='Z',grain=.32,scale=9)
mesh('Clouds',[(-12,9,-1.25),(12,9,-1.25),(12,9,6),(-12,9,6)],[(0,1,2,3)],sky)
mist = palette('Mist','528081','265968','214652',axis='Z',grain=.29,scale=11)
night = palette('Mountains','2c6069','163943','112e3a',axis='Z',grain=.33,scale=14)
for layer in range(2):
    y = 8-layer
    vs = []
    for i in range(321):
        x = -10 + i/16
        z = .72+(.73-layer*.14)*sin(x*1.7-1.2*layer)+.15*cos(x*3.7)+rng.uniform(-.05,.05)-layer*.49
        vs.extend([(x,y,-1.8),(x,y,z)])
    mesh('Ridge',vs,[(j,j+1,j+3,j+2) for j in range(0,640,2)],night if layer else mist)
moon = palette('Rice paper','d0c4a1','fff2ca',grain=.39,scale=12)
egg('Moon',(3.55,8.6,2.64),(.545,.12,.545),moon,n=64)
water = palette('Tide','081b27','0e323d','2f6268',grain=.24,axis='Z')
cube('Tide',(0,6,-2.23),(21,.1,3.84),water)
shine = palette('Lanterns','e57d35','ffde7d','fffac4')
for i in range(270):
    x,z=rng.uniform(-6,7),rng.uniform(-3.6,-.4)
    mat=shine if 2.45<x<3.37 and i%3 else mist
    cube('Glint',(x,5.89,z),(rng.uniform(.02,.32),.01,rng.uniform(.003,.012)),mat)
cube('Hull',(2.71,4.6,-.48),(2.44,.22,.19),shade)
cube('Roof',(2.57,4.57,.15),(1.91,.17,.056),shade)
cube('Cabin',(2.0,4.6,-.09),(.54,.16,.54),shade)
for i in range(5):
    x = 1.79+i*.395
    cube('Pillar',(x,4.6,-.11),(.035,.11,.53),shade)
    cube('Light',(x,4.49,-.01),(.108,.04,.128),shine)
for z in [-.27,-.21]:
    cube('Rail',(2.76,4.48,z),(2.22,.05,.018),shade)
line('Mast',[(2,4.55,0),(2,4.55,.46)],.018,shade)
mesh('Flag',[(2,4.54,.46),(2,4.54,.28),(1.64,4.54,.34)],[(0,1,2)],red)
for i in range(18):
    x=rng.uniform(2.04,4.4)
    z=rng.uniform(1.80,2.25)
    o=egg('Leaf',(x,1,z),(.082,.05,rng.uniform(.17,.34)),shade,n=10)
    o.rotation_euler.y=rng.uniform(-1,1)

for j in range(4):
    x=2.3+j*.216
    line('Branch',[(x,1.06,2.12),(x+.22,1.03,1.92),(x+.38,1,1.67)],.019,shade)
for j in range(6):
    x=1.72+j*.417
    ring('Bumper',(x,4.42,-.445),.063,.019,wood,vertical=True)
for x in [1.49,3.86]:
    cube('Post',(x,4.44,-.27),(.026,.03,.26),shade)
    line('Cable',[(x,4.44,-.16),(2.54+(x-2.54)*.65,4.43,.15)],.012,shade)
spark = palette('Ripples','3d5350','b57d41','f7c378')
for j in range(100):
    x=1.79+(j%5)*.402+rng.uniform(-.09,.09)
    z=-.68-rng.random()**2*1.78
    cube('Reflection',(x,4.37,z),(rng.uniform(.02,.16),.025,rng.uniform(.004,.017)),spark)
for j in range(3):
    x=1.88-j*.3
    z=1.28+.08*cos(j*2)
    line('Swallow',[(x-.09,3,z+.05),(x,3,z),(x+.07,3,z+.04)],.008,shade)
group('An')
hand = put('Grip',None,(0,0,-1.24))
wrist = put('Wrist',None,(-.245,0,-.049),hand)
egg('Palm',(-.134,.041,-.04),(.162,.12,.192),skin,hand)
fingers = []
for j in range(4):
    z=.091-j*.085
    finger = put('Curl',None,(.024,.081,z),hand)
    fingers.append(finger)
    egg('Finger',(-.055,0,0),(.137,.058,.048),skin,finger)
    egg('Knuckle',(.048,-.041,0),(.056,.087,.05),skin,finger)
    egg('Tip',(-.007,-.121,-.006),(.084,.048,.044),skin,finger)
thumb=egg('Thumb',(-.103,-.092,.051),(.141,.06,.068),skin,hand)
thumb.rotation_euler.y=-.59
egg('Nail',(-.023,-.145,.104),(.044,.011,.029),palette('Nail','a55739','f7bb8d'),hand)
shoulder = (-4.06,0,-2.18)
rig = arm.build('SleeveIK',shoulder,wrist,(2.14,1.99))
# Rigid sleeve sections follow the evaluated bones without deforming the cuff.
for j in [0,1]:
    length = [2.14,1.99][j]
    sleeve = put('UpperCloth' if not j else 'Cuff',None,(0,0,0))
    profile = [(0,0),(.215,0),(.228,.12),(.197,.43),(.207,.64),(.172,.74),
               (.19,.84),(.158,.94),(.166,1),(0,1)]
    lathe('Sleeve',[(r,l*length) for r,l in profile],cloth,parent=sleeve)
    for z in [.905,.974]:
        ring('Seam',(0,0,length*z),.17,.009,wood,sleeve)
    if j:
        ring('Hem',(0,0,length*.94),.165,.013,hemp,sleeve)
        for k in range(7):
            z=length*(.65+k*.024)
            ring('Gather',(0,0,z),.178+.014*cos(k*1.4),.012,cloth,sleeve)
    sleeve.parent=rig
    sleeve.parent_type='BONE'
    sleeve.parent_bone=['Upper','Lower'][j]
    sleeve.location=(0,-length,0)
    sleeve.rotation_euler.x=-pi/2

def ease(f,a,b):
    v=min(1,max(0,(f-a)/(b-a)))
    return v*v*(3-2*v)


group('Camera')
cam = put('Lens',bpy.data.cameras.new('Lens'),(.42,-10,-1.06))
cam.data.lens = 54
sc.camera = cam
for f in frames:
    a=power.angle(f)
    pivot.rotation_euler.y=a
    cord.rotation_euler.y=-a+.055*sin(max(0,f-50)*.37)*math.exp(-.07*max(0,f-50))
    key(pivot,f,'rotation_euler')
    key(cord,f,'rotation_euler')
    grasp=ease(f,1,15)-ease(f,51,67)
    hand.location=(-1.803*sin(a) - .59*(1-grasp),
                   -.34*(1-grasp),
                   1.32-1.803*cos(a)-.585-.32*(1-grasp))
    if f>50:
        # Let the cord swing freely as the wrist withdraws.
        hand.location.x=-1.803*sin(power.stop)-1.76*ease(f,50,76)
        hand.location.z=1.32-1.803*cos(power.stop)-.585-1.2*ease(f,51,75)
    hand.rotation_euler.y=-.1*(1-grasp)
    key(hand,f,'location','rotation_euler')
    for i,finger in enumerate(fingers):
        finger.rotation_euler.z=(1-ease(f,12+i,17+i)+ease(f,49+i,55+i))*1.3
        key(finger,f,'rotation_euler')
    cam.location.x=.47-.49*ease(f,7,38)+.31*ease(f,52,96)
    cam.location.y=-10+.79*ease(f,5,45)
    cam.rotation_euler=Vector((0,-cam.location.y,1.10)).to_track_quat('-Z','Y').to_euler()
    key(cam,f,'location','rotation_euler')

sc.frame_set(1)
fixed = layout.inspect_layout(['Pivot','BellRoot','Support'])
def checks():
    errors = arm.check_reach(rig,wrist,frames,.004)
    if errors:
        raise ValueError(f'Unreachable wrist targets {errors[:3]}')
    rows = framing.sample(['Pivot','BellRoot','LineTop','Striker'],frames,.035)
    if any(not r['safe'] for r in rows):
        raise ValueError(next(r for r in rows if not r['safe']))
    for f in frames:
        sc.frame_set(f)
        current = layout.inspect_layout(fixed['anchors'])
        if layout.compare(current,fixed):
            raise ValueError(f'Mount drift at {f}')
        if 18 <= f <= 50:
            point=cord.matrix_world @ Vector((0,0,-.585))
            if (hand.matrix_world.translation-point).length>.001:
                raise ValueError(f'Grip slipped at {f}')
    sc.frame_set(power.impact)
    d=abs(sc.objects['Striker'].matrix_world.translation.x)
    if abs(d+.15-.70)>.001:
        raise ValueError('Missed rim')
    return dict(locked=fixed,contact=power.impact,sample=power.sample_index(power.impact),
                fps=power.fps,frames=len(frames),checked_origins=len(rows),wrist_errors=errors)


report=checks()
(out/'review.json').write_text(json.dumps(report,indent=2))
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Ferry.blend'))
