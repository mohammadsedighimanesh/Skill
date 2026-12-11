# S14 (day 4 overcast morning, mourning begins; Siamak dead, boy silent) - screen-space matched
from motion_lib import Shot, ENV, COLORS
FAR, MID = 3000, 900
SKIN = (0.85, 0.35, 0.10)
T = 'overcast'
BUNDLE = (0.45, 0.30, 0.15)

def bg(S, far, mid=None):
    S.ridge(far, FAR, ENV['far'], name='far')
    if mid: S.ridge(mid, MID, ENV['mid'], name='mid')

def crowd(S, pts, face, pose='stand', nod=20, keys=None):
    for i, (u, vt, vb) in enumerate(pts):
        S.person('P', pose, u=u, vt=vt, vb=vb, face=face, rgb=COLORS[('P', 'P2', 'P3')[i % 3]], ground_pad=False,
                 keys=keys(i) if keys else [(0, {'nod': nod}), (6, {'nod': nod + 2})])

def SH001(n, d):
    S = Shot(n, d, lens=28, tod=T, hz=.15)
    bg(S, [(0, .1), (.5, .12), (1, .15)], [(0, 0), (.2, .1), (.4, .25), (.7, .22), (1, .2)])
    S.blob('ico', .88, .38, .2, .25, 12, ENV['bush'], 'bush')
    pts = [(.05, .58, .97), (.12, .62, .93), (.2, .6, .85), (.24, .55, .68), (.3, .55, .67), (.16, .45, .58), (.12, .25, .38), (.17, .28, .4)]
    for i, (u, vt, vb) in enumerate(pts):
        S.person('YW' if i in (1, 4) else 'P', 'stand', u=u, vt=vt, vb=vb, face=170, rgb=None if i in (1, 4) else COLORS[('P', 'P2', 'P3')[i % 3]],
                 ground_pad=False, keys=[(0, {'move': (0, 0, 0)}), (.5, {'move': (0, 0, 0)}), (8, {'move': (.6, 2.0, .3), 'bob': True})])
    S.cam_keys([(0, (0, 0, 0)), (8, (0, .5, 0))])
    return S

def SH002(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.25)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (.5, .25), (1, .2)])
    S.blob('cube', .75, .42, .35, .18, 6, ENV['seat'], 'platform_rock')
    for who, u, vt, vc in (('MW', .25, .08, .33), ('YW', .47, .17, .36)):
        S.person(who, 'stand', u=u, vt=vt, vc=vc, face=0,
                 keys=[(0, {'move': (0, 0, 0), 'nod': 20}), (.6, {'move': (0, 0, 0)}), (3.5, {'move': (0, -.35, 0), 'bob': True}), (6, {'move': (0, -.35, 0), 'nod': 25})])
    return S

def SH003(n, d):
    S = Shot(n, d, lens=35, tod=T, hz=.15)
    bg(S, [(0, .1), (1, .12)], [(0, .05), (.5, .15), (1, .15)])
    S.blob('cube', .55, .62, .32, .1, 7, ENV['seat'], 'seat')
    S.person('K', 'sitgroundslump', u=.35, vt=.55, vb=.9, face=20, keys=[(0, {'nod': 30}), (9, {'nod': 32})])
    crowd(S, [(.05, .1, .85), (.1, .15, .82), (.17, .15, .8), (.23, .17, .76), (.3, .15, .75),
              (.58, .2, .8), (.66, .17, .82), (.73, .15, .84), (.8, .12, .85), (.88, .1, .86), (.96, .08, .88)], face=0, nod=30)
    return S

def SH004(n, d):
    S = Shot(n, d, lens=35, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (.4, .25), (1, .3)])
    S.blob('cube', .45, .53, .3, .15, 7, ENV['seat'], 'seat')
    S.blob('ico', .85, .5, .25, .3, 8, ENV['rock'], 'rock')
    S.person('K', 'sitgroundslump', u=.3, vt=.25, vb=.82, face=20, keys=[(0, {'nod': 30}), (2, {'nod': 30}), (4, {'nod': 34}), (6, {'nod': 34})])
    return S

def SH005(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (1, .25)])
    S.person('OM', 'sitground', u=.6, vt=.15, vb=1.1, face=340, keys=[(0, {'nod': 15}), (1, {'nod': 15}), (4, {'nod': 35}), (6, {'nod': 35})])
    S.person('K', 'stand', u=.15, vt=-.05, vc=.45, face=70, keys=[(0, {'nod': 30}), (6, {'nod': 30})])
    return S

def SH006(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.2)
    bg(S, [(0, .15), (1, .15)], [(0, .25), (1, .3)])
    S.person('YW', 'crouch', u=.3, vt=.0, vb=1.0, face=80,
             keys=[(0, {'armR': 60, 'armL': 60, 'move': (0, 0, 0)}), (1, {'armR': 60, 'armL': 60, 'move': (0, 0, 0)}), (2.5, {'armR': 75, 'armL': 75}),
                   (3.5, {'armR': 10, 'armL': 10, 'pose': 'crouch'}), (5, {'pose': 'stand', 'move': (-.4, .2, 0)}), (6, {'move': (-.5, .2, 0)})])
    S.blob('ico', .55, .8, .22, .16, 2.4, BUNDLE, 'bundle')
    S.person('K', 'stand', u=.9, vt=.32, vc=.6, face=300, keys=[(0, {'nod': 30}), (6, {'nod': 30})])
    return S

def SH007(n, d):
    S = Shot(n, d, lens=50, pitch=-20, camz=.6, tod=T)
    S.sc.objects[n + '_ground'].data.materials[0] = S.mat(ENV['rock'])
    S.blob('ico', .35, .5, .7, .65, 1.2, BUNDLE, 'bundle')
    S.blob('cube', .85, .3, .25, .8, 1.3, COLORS['K'], 'arm')
    S.hand(.83, .78, .18, 1.0, SKIN, yaw=90)
    return S

def SH008(n, d):
    S = Shot(n, d, lens=35, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (.4, .35), (.7, .25), (1, .2)])
    S.blob('ico', .93, .2, .2, .4, 12, ENV['bush'], 'bushR')
    S.blob('ico', .55, .5, .22, .2, 12, ENV['bush'], 'bushM')
    S.quad('leopard', .78, .42, .58, 250, rgb=(0.95, 0.55, 0.05),
           keys=[(0, {'move': (0, 0, 0)}), (.8, {'move': (0, 0, 0)}), (4.5, {'move': (-1.6, -.8, 0)}), (5.5, {'down': 0}), (6.3, {'down': 1}), (7, {'down': 1})])
    return S

def SH009(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.35)
    bg(S, [(0, .32), (1, .35)], [(0, .25), (.25, .3), (.5, .4), (1, .45)])
    S.blob('ico', .62, .7, .5, .25, 9, ENV['rock'], 'rock')
    S.quad('ibex', .55, .02, .55, 270, rgb=(0.65, 0.55, 0.40), keys=[(0, {'face': 270}), (2, {'face': 270}), (4, {'face': 250}), (6, {'face': 250})])
    S.quad('ibex', .76, .15, .55, 260, rgb=(0.75, 0.62, 0.45), name='ibex2')
    S.quad('bird', .12, .7, .78, 270, rgb=(0.35, 0.30, 0.25), name='bird1', keys=[(0, {'move': (0, 0, 0)}), (2, {'move': (0, 0, 0)}), (4, {'move': (-.3, 0, 0)}), (6, {'move': (-.3, 0, 0)})])
    S.quad('bird', .2, .7, .78, 90, rgb=(0.35, 0.30, 0.25), name='bird2')
    return S

def SH010(n, d):
    S = Shot(n, d, lens=85, tod=T, hz=.4)
    bg(S, [(0, .5), (1, .55)], [(0, .45), (.15, .4), (.3, .42), (.5, .45), (.8, .55), (1, .62)])
    for i, (u, vt, vb, k) in enumerate([(.2, .35, .41, 'ibex'), (.27, .36, .42, 'ibex'), (.35, .37, .43, 'ibex'), (.42, .37, .43, 'leopard')]):
        S.quad(k, u, vt, vb, 90, depth=None, rgb=(0.1, 0.1, 0.1), name='sil%d' % i,
               keys=[(0, {'move': (0, 0, 0)}), (.5, {'move': (0, 0, 0)}), (6, {'move': (6, 0, 0)})])
    S.sky_only()
    return S

def SH011(n, d):
    S = Shot(n, d, lens=85, tod=T, hz=.3)
    bg(S, [(0, .15), (1, .2)], [(0, .3), (1, .35)])
    S.person('K', 'stand', u=.52, vt=.0, vc=.55, face=350, keys=[(0, {'nod': 12}), (1, {'nod': 12}), (3.5, {'nod': -6}), (6, {'nod': -6})])
    return S

def SH012(n, d):
    S = Shot(n, d, lens=50, pitch=-30, camz=.8, tod=T)
    S.sc.objects[n + '_ground'].data.materials[0] = S.mat(ENV['rock'])
    bg(S, [(0, .1), (1, .12)], None)
    S.blob('cube', .18, .3, .2, .7, 1.0, COLORS['K'], 'forearm')
    S.hand(.45, .65, .3, 1.0, SKIN, yaw=-70)
    return S

def SH013(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (1, .25)])
    S.person('OM', 'stand', u=.3, vt=.05, vc=.27, face=20, keys=[(0, {'nod': 20}), (6, {'nod': 22})])
    S.person('MW', 'stand', u=.65, vt=.15, vc=.35, face=340, keys=[(0, {'nod': 25}), (2, {'nod': 25}), (3.5, {'nod': 18, 'head': 320}), (6, {'nod': 22})])
    for i, (u, vt, vc) in enumerate([(.07, .28, .4), (.52, .4, .52), (.85, .38, .5), (.95, .38, .5)]):
        S.person('P', 'stand', u=u, vt=vt, vc=vc, face=0, rgb=COLORS[('P', 'P2', 'P3')[i % 3]], keys=[(0, {'nod': 25})])
    return S

def SH014(n, d):
    S = Shot(n, d, lens=35, tod=T, hz=.15)
    bg(S, [(0, .1), (1, .12)], [(0, .1), (1, .15)])
    S.person('K', 'sitgroundslump', u=.32, vt=.3, vb=.88, face=30, keys=[(0, {'nod': 30}), (6, {'nod': 30})])
    S.person('B', 'stand', u=.56, vt=.17, vb=.85, face=200, keys=[(0, {'nod': 20}), (6, {'nod': 22})])
    S.person('OM', 'sitgroundslump', u=.65, vt=.3, vb=.85, face=330, keys=[(0, {'nod': 30}), (6, {'nod': 30})])
    crowd(S, [(.05, .4, .9), (.15, .35, .75), (.42, .35, .7), (.8, .35, .85), (.9, .38, .9), (.98, .3, .75)], face=60, pose='sitground', nod=25)
    return S

def SH015(n, d):
    S = Shot(n, d, lens=28, tod=T, hz=.15)
    bg(S, [(0, .1), (.5, .1), (1, .12)], [(0, 0), (.15, .05), (.3, .15), (.6, .2), (1, .2)])
    S.blob('ico', .65, .37, .1, .1, 15, ENV['bush'], 'bush')
    S.light_keys([(0, 2), (8, 2), (11.5, 0)])
    w = S.sc.world.node_tree.nodes['Background'].inputs['Strength']
    for t, v in ((0, .45), (8, .45), (11.5, 0)):
        w.default_value = v; w.keyframe_insert('default_value', frame=1 + int(t * 24))
    return S

def SH016(n, d):
    S = Shot(n, d, lens=50, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (1, .25)])
    S.person('OM', 'stand', u=.7, vt=.12, vc=.36, face=300, keys=[(0, {'nod': 20, 'head': 300}), (3.5, {'nod': 20}), (5, {'head': 270, 'nod': 5}), (7, {'nod': 5})])
    S.person('MW', 'stand', u=.23, vt=.0, vc=.27, face=60,
             keys=[(0, {'armR': 60, 'armL': 50, 'nod': 20}), (1, {'armR': 60, 'armL': 50}), (2.5, {'armR': 90, 'armL': 80}), (4, {'armR': 40, 'armL': 30}), (7, {'armR': 40, 'armL': 30})])
    return S

def SH017(n, d):
    S = Shot(n, d, lens=35, tod=T, hz=.2)
    bg(S, [(0, .1), (1, .12)], [(0, .2), (1, .25)])
    S.person('K', 'sitground', u=.3, vt=.2, vb=.95, face=70,
             keys=[(0, {'nod': 15, 'armR': 0}), (1, {'nod': 15}), (3, {'nod': -15}), (4, {'armR': 0}), (7, {'armR': 100, 'nod': -15}), (9, {'armR': 100})])
    S.person('B', 'stand', u=.68, vt=.03, vb=1.0, face=260, keys=[(0, {'nod': 25}), (9, {'nod': 25})])
    crowd(S, [(.5, .25, .4), (.58, .27, .42), (.85, .25, .45), (.93, .27, .48)], face=0)
    return S

SHOTS = {f'SH{i:03d}': globals()[f'SH{i:03d}'] for i in range(1, 18)}
