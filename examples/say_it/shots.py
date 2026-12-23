# SPDX-License-Identifier: GPL-3.0-or-later
# Blocky Shorts 2.0 example "Say It". Copyright (C) 2026 the Blocky Shorts authors.
# The staging: every pose is a pure function of the shot and the time. Set pieces built here: the light blocks that
# fly in and build things and the car; the glass-domed rocket and deep space come from engine/space.py.
import math

import motion as Mo
import sets as SE
import space as SP
from cams import mm, rack
from motion import base, hop, lerp, ss

GS = Mo.GRASS_SINK
FPS = 30


# ------------------------------------------------------------------ space
EARTH_C = (0.0, -78.0, 40.0)
EARTH_R = 70.0

SETS = {"street": lambda ctx: SE.Town(blades=95000, blade_area=(-5.5, 6.5, -0.85, 8.5), flowers=2600, traffic=False),
        "space": lambda ctx: SP.DeepSpace(ctx, earth_c=EARTH_C, earth_r=EARTH_R)}
DETAIL = {"hA": dict(locks=34, watch=("#3a2a20", "#f4f1e8")),
          "hB": dict(nape=True, bracelet=("#2fd0bd", "#ffffff", "#ffd23a"), thread="#e0b060"),
          "eA": dict(watch=("#1a1a1a", "#d9dce2")), "eB": dict(nape=True), "eC": dict()}
FOLK = {
    "eA": dict(skin="#e0ac7e", shirt="#3a5a8a", pants="#2b2f3a", shoes="#3a2a20", sole="#1a1a1a", hair="#3a2414",
               hairStyle="shaggy", accent="#f4f1e8", print="ring", cheeks="none"),
    "eB": dict(skin="#8d5a3a", shirt="#2fa86a", pants="#c89a5a", shoes="#f4f4f2", sole="#e8402a", hair="#1a1210",
               hairStyle="puffs", accent="#ffd23a", print="star", cheeks="blush"),
    "eC": dict(skin="#f0c8a0", shirt="#d8d0c0", pants="#5a6a7a", shoes="#2a2a2e", sole="#1a1a1a", hair="#d8d8d8",
               hairStyle="shaggy", accent="#8a3a2a", print="ring", cheeks="none"),
}
CAST = {"hA": ("KID_A", 1.0), "hB": ("KID_B", 1.0), "eA": (FOLK["eA"], 1.2), "eB": (FOLK["eB"], 0.95), "eC": (FOLK["eC"], 1.15)}
MOOD = {"street": "earth", "space": "deep_space"}
POST = {"earth": dict(bloom=(0.72, 0.5), vignette=0.14, vig_color=(0.06, 0.035, 0.02), ca=0.006, ghosts=(4.0, 0.12)),
        "deep_space": dict(bloom=(0.7, 0.65), vignette=0.2, vig_color=(0.0, 0.0, 0.02), ca=0.008)}  # no ghosts in space: the sun stacked a column of orbs
# cinematic golden hour: the sun cheated behind every subject (rims, glow in the haze), a soft key beside the lens
LOOK = dict(sun_dir=(0, 15), cheat=(28, 14), sun_color="#ffbf7a", sun=7.0, sun_angle=1.0, amb=0.085, bounce=0.14,
            bounce_color="#ffe0bf", sky_sat=1.1, sky_val=0.95, cloud_lit=(1.35, 1.0, 0.72, 1.0), cloud_dark=(0.5, 0.45, 0.56, 1.0),
            disc=0.4, haze=("#ffdcb4", 0.0024, 0.65, (160.0, 40.0, 160.0)), air_end=260.0, wear=1.0, film=("AgX", "Punchy"),
            ev=0.5, mood_ev={"deep_space": 0.3}, fstop=2.8, handheld=1.0, key=8.5, key_size=1.2, key_at=(0.9, 0.5, 0.1), sensor=36.0, shutter=0.5)


# ------------------------------------------------------------------ the street layout (characters face +z, lenses look back to -z)
HERO = (0.0, 3.0)
FRIEND = (1.45, 3.55)
FR_YAW = -0.55
HOUSE = (-2.7, 0.9)
T_HOUSE = 2.62
ROAD_Z = -4.3
T_CAR = 5.35
RK = (3.5, 0.6)          # the rocket's pad on the lawn
LEG = 0.5                # the rocket stands on its fins, nozzle half a metre up
RF = 3.2 + LEG           # the dome floor above the pad
T_ROCKET = 8.3
T_FIRE = 11.05
T_LIFT = 12.05
SEAT = {"hA": -0.41, "hB": 0.41}  # side by side in the dome
DOME_H = 2.25            # the dome's height over its floor (radius 1.0)


def rocket_y(t):
    return 0.0 if t < T_LIFT else 3.2 * (t - T_LIFT) ** 2


def car_x(t):
    return -4.0 if t < T_CAR + 0.55 else -4.0 + 20.0 * (t - T_CAR - 0.55) ** 2


def in_dome(key, t, o=None, space=False, lift=0.0):
    """a kid standing in the rocket's dome (both face the dome's front, +z)"""
    if space:
        x, z, y0 = SEAT[key], 0.0, RF
    else:
        x, z, y0 = RK[0] + SEAT[key], RK[1], RF + lift
    p = base(x, z, 0.0, 1, o, 0.0)
    p["y"] += y0
    return p


SPACE_SHOTS = ("S15", "S16", "S17", "S18", "S19", "S20")


def poses(sid, a, t):
    tau = t - a
    out = {}
    if sid not in SPACE_SHOTS:
        for key in ("eA", "eB", "eC"):
            out[key] = (folk(key, t), "happy", {})
    hero_stand = lambda o=None: base(HERO[0], HERO[1], 0.0, 1, o, GS)
    her_cross = lambda o=None: base(FRIEND[0], FRIEND[1], FR_YAW, 1, dict(dict(armL=0.75, armR=0.72, outL=-1.02, outR=-0.98), **(o or {})), GS)
    if sid in ("S01", "S02"):
        # the rule: arms open to the sky, he rises onto his toes, follows the blocks with his head, says the word
        up = ss(0.1, 0.9, t)
        p = hero_stand(dict(armL=lerp(0.1, 2.2, up) + 0.08 * math.sin(t * 3.1), armR=lerp(0.1, 2.3, up) + 0.08 * math.sin(t * 2.7 + 1),
                            outL=0.5 * up, outR=0.5 * up, headPitch=-0.35 * up + 0.06 * math.sin(t * 2.2),
                            headYaw=0.3 * math.sin(t * 1.7) * up, sway=0.04 * math.sin(t * 1.9)))
        p["y"] += 0.025 * up + 0.012 * math.sin(t * 4.4) * up
        out["hA"] = (p, "joy" if t > 1.7 else "curious", {"look": (0.25 * math.sin(t * 1.7), 0.9 * up)})
    elif sid == "S03":
        # the house shoots up behind him: he turns, hops back a step, points at it
        turn = ss(0.0, 0.4, tau)
        back = ss(0.2, 0.55, tau)
        p = base(HERO[0] + 0.25 * back, HERO[1] + 0.35 * back, -0.5 * turn, 1,
                 dict(armL=lerp(1.3, 0.5, turn), armR=lerp(1.35, 1.75, turn), outL=0.2, outR=0.05, headYaw=-0.4 * turn, headPitch=-0.2,
                      pitch=0.08 * back), GS)
        p["y"] += hop(tau, 0.2, 0.3, 0.08)
        out["hA"] = (p, "shock" if tau < 0.5 else "joy", {"look": (-0.6, 0.3)})
    elif sid == "S04":
        q = her_cross(dict(headYaw=0.15 + 0.08 * math.sin(t * 1.3), headPitch=0.05 + 0.04 * ss(0.3, 0.8, tau), sway=0.03 * math.sin(t * 1.1),
                           twist=0.04 * math.sin(t * 0.9)))
        out["hB"] = (q, "sad", {"blinks": [(a + 0.45, 0.2)], "look": (-0.5, 0.0)})
    elif sid == "S05":
        p = hero_stand(dict(headYaw=-0.55 * ss(0.0, 0.4, tau), armL=0.45, armR=0.5, outL=-0.35, outR=-0.35))
        out["hA"] = (p, "sly", {"look": (-0.7, 0.0)})
    elif sid == "S06":
        p = hero_stand(dict(armR=lerp(0.3, 1.7, ss(0.0, 0.3, tau)), outR=0.2, headYaw=-0.4 + 0.8 * ss(0.8, 1.2, tau)))
        out["hA"] = (p, "joy", {})
        jump = ss(0.95, 1.15, tau)
        q = her_cross(dict(headYaw=-0.6 + 0.9 * ss(0.85, 1.2, tau), pitch=-0.12 * jump))
        q = base(FRIEND[0] + 0.2 * jump, FRIEND[1] + 0.25 * jump, FR_YAW, 1, {k_: v_ for k_, v_ in q.items() if k_ not in ("x", "y", "z", "yaw")}, GS)
        out["hB"] = (q, "shock" if tau > 0.9 else "sad", {})
    elif sid == "S07":
        k = ss(0.0, 0.25, tau)
        q = her_cross(dict(armL=lerp(0.75, 0.35, k), armR=lerp(0.72, 0.4, k), outL=lerp(-1.02, 0.25, k), outR=lerp(-0.98, 0.25, k),
                           headYaw=-0.5 + 0.35 * ss(0.1, 0.6, tau), headPitch=-0.05 - 0.08 * k, pitch=-0.1 * k, sway=-0.04 * k))
        out["hB"] = (q, "shock", {"look": (-0.3, 0.0)})
    elif sid == "S08":
        k = Mo.popT(tau, 0.05, 0.35)
        p = hero_stand(dict(armL=lerp(0.4, 2.0, k), armR=lerp(0.4, 2.0, k), outL=lerp(0.1, 0.9, k), outR=lerp(0.1, 0.9, k), pitch=0.1 * k, headPitch=-0.1))
        out["hA"] = (p, "joy", {})
    elif sid == "S09":
        p = base(HERO[0], HERO[1], Mo.yaw_to(HERO, RK), 1, dict(armR=2.4 + 0.15 * math.sin(t * 7), outR=0.25, armL=0.6, outL=0.3, headPitch=-0.45), GS)
        p["y"] += hop(tau, 0.5, 0.3, 0.1)
        out["hA"] = (p, "joy", {"look": (0.6, 0.8)})
        # both turn to watch it grow (seen over her shoulder)
        to_rk = Mo.yaw_to(FRIEND, RK)
        q = base(FRIEND[0], FRIEND[1], to_rk, 1, dict(armL=0.3, armR=0.3, outL=0.3, outR=0.3, headPitch=-0.45 + 0.1 * math.sin(t * 2)), GS)
        out["hB"] = (q, "shock", {"look": (0.0, 0.9)})
    elif sid == "S10":
        k = ss(0.2, 0.5, tau)
        fist = ss(0.45, 0.65, tau)
        q = her_cross(dict(armL=lerp(0.3, 1.9, fist), armR=lerp(0.3, 2.0, fist), outL=0.3 - 0.2 * fist, outR=0.3 - 0.2 * fist,
                           headYaw=0.4 - 0.25 * k, headPitch=-0.4 + 0.25 * k))
        q["y"] += hop(tau, 0.5, 0.28, 0.07)
        q, ql = Mo.laugh(q, t, 0.45 * k, 5.0, 1.0)
        out["hB"] = (q, "shock" if k < 0.5 else "joy", {"laugh": ql})
    elif sid in ("S11", "S12", "S13"):
        shake = ss(T_FIRE, T_FIRE + 0.4, t)
        for key in ("hA", "hB"):
            j = 0.005 * shake * math.sin(t * 61 + (0 if key == "hA" else 1.7))
            inner, outer = ("armL", "armR") if key == "hA" else ("armR", "armL")  # the inner arms down, the outer hands on the rim
            grip = {inner: 0.15, outer: 0.95, "outL": 0.1, "outR": 0.1, "headPitch": -0.3 if t < T_FIRE else -0.1, "sway": j * 4}
            p = in_dome(key, t, grip)
            p["x"] += j
            out[key] = (p, "joy" if (key == "hB" or t < T_FIRE) else "shock", {})
    elif sid == "S14":
        g = ss(T_LIFT, T_LIFT + 0.5, t)  # the g-force pushes them down, knees soft, heads tipped back
        for key in ("hA", "hB"):
            inner, outer = ("armL", "armR") if key == "hA" else ("armR", "armL")
            o = {inner: 0.15, outer: 0.7, "outL": 0.0, "outR": 0.0, "headPitch": -0.25 * g, "pitch": 0.05 * g}
            p = in_dome(key, t, o, lift=rocket_y(t))
            p["y"] -= 0.04 * g
            out[key] = (p, "shock" if key == "hA" else "joy", {})
    else:  # space
        drift = space_drift(t)
        for key in ("hA", "hB"):
            o = dict(armL=0.9, armR=0.9, outL=0.02, outR=0.02, headPitch=0.25)
            emo, ex = "curious", {"look": (0.0, -0.5)}
            if key == "hB" and sid == "S17":
                o.update(headYaw=-0.6 * ss(0.1, 0.5, tau), headPitch=0.05)
                emo, ex = "happy", {"look": (-0.8, 0.0)}
            if key == "hA" and sid == "S19":
                o.update(headPitch=0.2 - 0.1 * ss(0.3, 0.9, tau))
                emo = "shock" if tau < 0.7 else "love"
                ex = {"look": (0.0, -0.3)}
            if sid == "S20":
                emo = "love"
                ex = {}
            p = in_dome(key, t, o, space=True)
            # zero gravity: they drift up off the floor, legs dangling, arms floating out
            ph = 0.0 if key == "hA" else 1.9
            p = Mo.floating(p, t, 0.14 + 0.03 * math.sin(t * 0.9 + ph), ph, 0.8)
            p["pitch"] += 0.05 * math.sin(t * 0.7 + ph)
            if sid in ("S15", "S20"):
                p["yaw"] += 0.2 * math.sin(t * 0.9 + ph)
                p["twist"] += 0.15 * math.sin(t * 1.1 + ph)
                p["headYaw"] += 0.25 * math.sin(t * 0.8 + ph + 1.0)
            out[key] = (dict(p, y=p["y"] + drift[1], x=p["x"] + drift[0]), emo, dict(ex, air=1.0))
    return out


def folk(key, t):
    """life across the street: a man walks east on the far pavement, a girl walks west, an old man by his gate
    watches (and looks up at the launch)"""
    if key == "eA":
        ts = T_FIRE - 0.3
        tw = t if t < ts else ts + 0.35 * (1 - math.exp(-(t - ts) / 0.35))  # he slows down instead of freezing mid-step
        p = Mo.walk(-13.0, -10.55, math.pi / 2, tw, 0.0, 1.15, 1.2, None, Mo.SINK)
        k = ss(ts, ts + 0.45, t)
        if k > 0:
            pt = ss(ts + 0.35, ts + 0.8, t)
            for j in ("legL", "legR", "armL", "twist", "sway", "bob"):
                if j in p:
                    p[j] *= 1 - k
            p["yaw"] = lerp(math.pi / 2, 0.25, k)  # turns to the lawn across the street
            p.update(armR=lerp(p.get("armR", 0.0), 2.3, pt), outR=0.15 * pt, headPitch=-0.35 * pt, pitch=0.05 * (1 - k))
        return p
    if key == "eB":
        ts = T_FIRE + 0.2
        tw = t if t < ts else ts + 0.3 * (1 - math.exp(-(t - ts) / 0.3))
        p = Mo.walk(11.0, -10.2, -math.pi / 2, tw, 0.0, 0.9, 0.95, None, Mo.SINK)
        k = ss(ts, ts + 0.45, t)
        if k > 0:
            for j in ("legL", "legR", "armL", "armR", "twist", "sway", "bob"):
                if j in p:
                    p[j] *= 1 - k
            up = ss(T_LIFT, T_LIFT + 0.7, t)
            p["yaw"] = lerp(-math.pi / 2, 0.15, k)  # turns to the rocket
            p.update(headPitch=0.05 - 0.55 * up, armL=0.9 * up, armR=0.9 * up, outL=0.1 * up, outR=0.1 * up,
                     pitch=-0.04 * up)  # hands up to her face
        return p
    look_up = ss(T_LIFT, T_LIFT + 0.8, t)
    return base(-6.2, -11.9, 0.2, 1.15, dict(headPitch=0.05 - 0.5 * look_up, armR=0.3 + 1.6 * ss(T_LIFT + 0.3, T_LIFT + 0.7, t),
                                              outR=0.3, headYaw=0.3 * ss(5.6, 6.2, t) - 0.3 * ss(6.3, 6.8, t)), Mo.SINK)


BLOCK_GLOW = {"S06": 0.5}  # the light blocks' glow per setup (1 = as built)
EARTH_BEHIND = {"S16": ("hB", 11.0), "S17": ("hB", 10.0), "S19": ("hA", 11.0)}
EARTH_SPIN = {"S18": 0.0}  # radians added to the Earth's turn for a setup
SMOOTH_GLASS = ("S14", "S15", "S18", "S20")  # wides (and the S18 lens inside): blended glass, no speckle
NO_GLASS = ("S11", "S13", "S16", "S17", "S19")  # close-ups through the dome: the glass only milked the faces


def glass_vis(ctx, rec, frame):
    import bpy
    sid = ctx.shot["id"]
    d = bpy.data.objects.get("rk_dome")
    if d is not None:
        rec.vis(d, sid not in NO_GLASS and sid not in SMOOTH_GLASS, frame)
    b = bpy.data.objects.get("rk_domeB")
    if b is not None:
        rec.vis(b, sid in SMOOTH_GLASS, frame)  # (whose close-up, limb elevation deg)


def earth_at(sid):
    """where the Earth goes for a space setup: its own place, or behind a close-up so its glowing curve fills the
    background (cheated like the sun on the street)"""
    if sid not in EARTH_BEHIND:
        return EARTH_C
    key, e_deg = EARTH_BEHIND[sid]
    off = LENS[sid]["off"]
    face_ = (SEAT[key], RF + 1.3, 0.0)
    return SP.earth_behind((face_[0] + off[0], face_[1] + off[1], face_[2] + off[2]), face_, e_deg, EARTH_R)


def space_drift(t):
    return (0.05 * math.sin(t * 0.4), 0.06 * math.sin(t * 0.55))


# ------------------------------------------------------------------ the light blocks (things get built out of them)
NB = 110
BUILDS = [  # (start, duration, target centre, target half-size, sky source)
    (0.0, 1.9, (HERO[0], 1.6, HERO[1]), (1.3, 1.3, 1.3), (0.0, 5.0, 0.5)),
    (T_HOUSE - 0.35, 0.8, (HOUSE[0], 1.4, HOUSE[1]), (1.4, 1.2, 1.2), (-3.0, 8.0, -3.0)),
    (T_CAR - 0.1, 0.65, (-4.0, 0.5, ROAD_Z), (1.3, 0.4, 0.6), (-4.0, 6.0, -8.0)),
    (T_ROCKET - 0.2, 1.2, (RK[0], 2.3, RK[1]), (0.8, 2.2, 0.8), (5.0, 9.0, -4.0)),
]


def block_at(i, t):
    """one block: falls out of the sky on a curving path, lands on the thing being built, flashes and is absorbed"""
    b = BUILDS[0] if i < 30 else BUILDS[1 + (i % 3)]  # 30 for the opening, the rest shared between the builds
    t0, dur, c, hs, src = b
    ti = t0 + dur * 0.85 * Mo.h01(i * 13 + 2)
    fl = 0.45 + 0.25 * Mo.h01(i * 5 + 3)
    u = (t - ti) / fl
    if u < 0 or u > 1.25:
        return None
    sx = src[0] + 5.0 * (Mo.h01(i * 3 + 4) - 0.5)
    sy = src[1] + 3.0 * Mo.h01(i * 3 + 5)
    sz = src[2] + 5.0 * (Mo.h01(i * 3 + 6) - 0.5)
    ex = c[0] + hs[0] * (2 * Mo.h01(i * 11 + 7) - 1)
    ey = c[1] + hs[1] * (2 * Mo.h01(i * 11 + 8) - 1)
    ez = c[2] + hs[2] * (2 * Mo.h01(i * 11 + 9) - 1)
    if b is BUILDS[0]:  # the opening: they swirl around him instead of landing on anything
        ang = 6.0 * u + Mo.h01(i) * 6.28
        ex, ez = c[0] + math.cos(ang) * hs[0] * 1.2, c[2] - abs(math.sin(ang)) * hs[2] * 1.2  # behind him: never through the lens
    v = min(1.0, u)
    e = v * v * (3 - 2 * v)
    arc = 1.5 * math.sin(math.pi * v)
    x = sx + (ex - sx) * e + arc * (Mo.h01(i + 90) - 0.5)
    y = sy + (ey - sy) * (v ** 1.6)
    z = sz + (ez - sz) * e + arc * (Mo.h01(i + 91) - 0.5)
    s = 0.26 * (0.7 + 0.6 * Mo.h01(i * 17)) * (1.0 if u <= 1 else max(0.0, 1 - (u - 1) / 0.25))
    s *= 1.0 + 0.55 * math.exp(-((u - 1.0) / 0.07) ** 2)  # a snap as it lands
    rot = (t * (2 + 3 * Mo.h01(i + 40)), t * (1.5 + 2 * Mo.h01(i + 41)), 0.0)
    return (x, y, z), s, rot


# ------------------------------------------------------------------ the rocket
# ------------------------------------------------------------------ props per set
def setup(ctx):
    import bpy
    import cars as CARS
    import core
    import fx
    import geo
    import mats
    R = ctx.set.root
    rk, fire = SP.domed_rocket("rk", R, dome_h=DOME_H, leg=LEG, street=ctx.set_name != "space")
    if ctx.set_name == "space":
        sun = ctx.set.sun
        eg = ctx.set.g
        ctx.set.spin = lambda: EARTH_SPIN.get(ctx.shot["id"], 0.0)

        def space_fx(rec, frame, t):
            rec.set(eg, "location", earth_at(ctx.shot["id"]), frame)
            glass_vis(ctx, rec, frame)
            d = space_drift(t)
            rec.set(rk, "location", (d[0], d[1], 0.0), frame)
            rec.set(rk, "rotation_euler", (0.03 * math.sin(t * 0.3), 0.22 * t, 0.035 + 0.02 * math.sin(t * 0.21)), frame)  # a slow tumble
            fire.set(rec, frame, t, 0.0)
            # the sun: hidden behind the Earth, it comes up over the edge in S18
            if t < 17.15:
                sy = -190.0
            elif t < 18.6:
                u = min(1.0, (t - 17.2) / 1.4)
                sy = -157.0 + 26.0 * u  # steady: the top touches the limb as S18 opens, the disc clears it at the cut
            else:
                sy = -80.0
            rec.set(sun, "location", (-120.0, sy, 520.0), frame)
        ctx.set.other.append(space_fx)
        return
    house = SE.PopHouse("ph_house", R, (HOUSE[0], 0, HOUSE[1]), T_HOUSE, "#e8d8b8", "#8a3a2a", 2.3, 0.3, 3, False)
    car = CARS.Car("rcar", R, "#d8322b", "sedan", 0.62)
    bm = mats.emissive("#ffd9a0", 9.0)
    bm_em = next((n_ for n_ in bm.node_tree.nodes if n_.type == "EMISSION"), None)
    bm_e0 = bm_em.inputs[1].default_value if bm_em is not None else 0.0
    cube = geo.rbox(1.0, 1.0, 1.0, 0.12)
    blocks = [core.mesh(f"blk{i}", cube, bm, R, s=0.0, shadow=False) for i in range(NB)]
    gl = bpy.data.lights.new("blk_L", "POINT")
    gl.color = (1.0, 0.82, 0.6)
    gl.shadow_soft_size = 1.0
    glo = bpy.data.objects.new("blk_L", gl)
    core.coll().objects.link(glo)
    glo.parent = R
    smoke = fx.Particles("rk_smoke", 140, "smoke")
    sparks = fx.Particles("rk_sparks", 140, "glow")
    pad_dust = fx.Particles("pad_dust", 26, "smoke")
    car_dust = fx.Particles("car_dust", 18, "smoke")
    # life behind the action: parked cars along the far kerb, a car on the far lane, birds, a kite over the roofs
    for i, (x, col, yaw) in enumerate(((-9.5, "#2a5a8a", 0.0), (7.8, "#e8e4da", math.pi), (15.5, "#3a3a40", 0.0))):
        pc = CARS.Car(f"park{i}", R, col, "wagon" if i == 1 else "sedan", 0.62)
        pc.g.location = (x, 0.0, -9.25)
        pc.g.rotation_euler = (0.0, yaw, 0.0)
    far = CARS.Car("farcar", R, "#f2c230", "sedan", 0.62)
    birds = []
    wing = geo.polygon([(0.0, -0.1), (0.42, -0.06), (0.32, 0.05), (0.0, 0.0)], 0.004, "birdwing", bevel=0.0)
    dark = mats.plastic("#2a2624", rough=0.7, cc=0.0, micro=False)
    for i in range(7):
        b = core.node(f"bird{i}", R)
        core.mesh(f"birdb{i}", geo.rbox(0.07, 0.07, 0.3, 0.03), dark, b)
        wl = core.node(f"birdwl{i}", b)
        wr = core.node(f"birdwr{i}", b)
        core.mesh(f"birdwlm{i}", wing, dark, wl, r=(-math.pi / 2, 0, 0))
        core.mesh(f"birdwrm{i}", wing, dark, wr, r=(-math.pi / 2, 0, 0), s=(-1, 1, 1))
        birds.append((b, wl, wr, i))
    kite = core.node("kite", R)
    kc = mats.plastic("#e8402a", rough=0.5, cc=0.2, micro=False)
    core.mesh("kite_sail", geo.polygon([(-0.55, 0.15), (0.0, -0.9), (0.55, 0.15), (0.0, 0.9)], 0.01, "kitesail", bevel=0.0), kc, kite)
    core.mesh("kite_x", geo.rbox(0.02, 1.8, 0.02, 0.005), mats.plastic("#ffd23a", rough=0.5, cc=0.0, micro=False), kite, p=(0, 0, 0.01))
    tail = [core.mesh(f"kite_t{j}", geo.rbox(0.12, 0.05, 0.02, 0.01), mats.plastic("#ffd23a" if j % 2 else "#2a7de1", rough=0.6, cc=0.0, micro=False), R)
            for j in range(9)]

    def street_fx(rec, frame, t):
        house.set(rec, frame, t, "grow")
        glass_vis(ctx, rec, frame)
        fx_ = 22.0 - 5.0 * t
        rec.set(far.g, "location", (fx_, 0.0, -7.6), frame)
        rec.set(far.g, "rotation_euler", (0.0, math.pi, 0.0), frame)
        far.spin(rec, frame, fx_ * 2.4)
        for b, wl, wr, i in birds:  # a loose V, flapping out of step, gliding now and then
            row = (i + 1) // 2
            side = -1 if i % 2 else 1
            x = -32.0 + 4.2 * t - 1.6 * row
            y = 15.0 + 0.6 * math.sin(t * 0.8 + i) + 0.4 * row
            z = -26.0 + side * 1.3 * row
            rec.set(b, "location", (x, y, z), frame)
            rec.set(b, "rotation_euler", (0.0, math.pi / 2, 0.05 * math.sin(t * 1.3 + i)), frame)
            glide = 0.5 + 0.5 * math.sin(t * 0.9 + i * 1.3)
            fl = (1 - 0.7 * ss(0.6, 0.9, glide)) * 0.75 * math.sin(t * 2 * math.pi * 3.6 + i * 0.9)
            rec.set(wl, "rotation_euler", (0.0, 0.0, fl), frame)
            rec.set(wr, "rotation_euler", (0.0, 0.0, -fl), frame)
        kp = (-11.0 + 0.5 * math.sin(t * 0.7), 13.5 + 0.4 * math.sin(t * 1.1), -24.0)
        rec.set(kite, "location", kp, frame)
        rec.set(kite, "rotation_euler", (0.15 * math.sin(t * 1.3), 0.3, 0.25 * math.sin(t * 0.9)), frame)
        for j, o in enumerate(tail):
            rec.set(o, "location", (kp[0] + 0.12 * j * math.sin(t * 2.2 - j * 0.6), kp[1] - 0.9 - 0.28 * j, kp[2] + 0.05 * j), frame)
            rec.set(o, "rotation_euler", (0.0, 0.0, 0.4 * math.sin(t * 2.2 - j * 0.6)), frame)
        # the car: assembles from blocks, then launches toward the lens
        cs = Mo.ease_out_back(min(1.0, max(0.0, (t - T_CAR - 0.1) / 0.45)), 1.8) if t > T_CAR + 0.1 else 0.0
        x = car_x(t)
        acc = ss(T_CAR + 0.55, T_CAR + 0.75, t) * (1 - 0.4 * ss(T_CAR + 1.0, T_CAR + 1.4, t))
        rec.set(car.g, "location", (x, 0.0, ROAD_Z), frame)
        rec.set(car.g, "rotation_euler", (0.0, 0.0, 0.045 * acc + Mo.wobble(t, T_CAR + 0.5, 0.03, 3.5, 5)), frame)
        rec.set(car.g, "scale", (cs, cs, cs), frame)
        car.spin(rec, frame, -(x + 4.0) * 2.4)
        # the rocket: grows up out of the lawn from blocks, ignites, lifts off
        gy = ss(T_ROCKET, T_ROCKET + 0.9, t)
        gs = max(0.001, Mo.ease_out_back(gy, 1.4)) if t > T_ROCKET else 0.0
        ly = rocket_y(t)
        shake = 0.012 * ss(T_FIRE, T_FIRE + 0.4, t) * (1 if t < T_LIFT + 0.6 else 0.4)
        rec.set(rk, "location", (RK[0] + shake * math.sin(t * 57), ly, RK[1] + shake * math.cos(t * 49)), frame)
        w = (0.6 + 0.4 * gy) if t > T_ROCKET else 0.0
        rec.set(rk, "scale", (w, gs, w), frame)
        fk = ss(T_FIRE, T_FIRE + 0.35, t) * (0.55 if t < T_LIFT else 1.0)
        fire.set(rec, frame, t, fk)
        noz = (RK[0], ly + LEG, RK[1])
        smoke.set(rec, frame, fx.smoke_trail(t, T_LIFT - 0.3, lambda te: (RK[0], rocket_y(te) + LEG, RK[1]), (0, -1, 0), rate=55, life=2.0, k=1.1, seed=4, ground=0.0)[-140:]
                  if t > T_LIFT - 0.3 else [])
        if t > T_FIRE - 0.1:
            big = lambda L: [dict(q, size=q["size"] * 0.4, a=min(1.0, q["a"] * 1.8)) for q in L]
            sp = lambda tt: big(fx.sparks(tt, T_FIRE - 0.1, lambda te: noz, (0, -1, 0), rate=150, k=1.2, seed=8))
            sparks.set(rec, frame, fx.streak(sp(t), sp(t - 1.0 / 60.0), k=0.6, cap=14.0)[-140:])  # 180 deg shutter at 30 fps: 1/60 s of travel
        else:
            sparks.set(rec, frame, [])
        # dust: a ring blown off the lawn at ignition, a puff kicked up behind the car as it launches
        pad_dust.set(rec, frame, fx.dust(t, T_FIRE + 0.15, (RK[0], 0.03, RK[1]), 1.5, 11, (0.74, 0.68, 0.56), 26) if t > T_FIRE + 0.1 else [])
        car_dust.set(rec, frame, fx.dust(t, T_CAR + 0.6, (car_x(T_CAR + 0.6) - 0.9, 0.03, ROAD_Z), 0.9, 12, (0.66, 0.62, 0.58), 18)
                     if T_CAR + 0.55 < t < T_CAR + 3.0 else [])
        # the blocks and their light
        cx = cy = cz = 0.0
        n = 0
        for i, o in enumerate(blocks):
            st = block_at(i, t)
            if st is None:
                rec.set(o, "scale", (0, 0, 0), frame)
                continue
            p, s, r = st
            rec.set(o, "location", p, frame)
            rec.set(o, "scale", (s, s, s), frame)
            rec.set(o, "rotation_euler", r, frame)
            cx, cy, cz, n = cx + p[0], cy + p[1], cz + p[2], n + 1
        if n:
            rec.set(glo, "location", (cx / n, cy / n, cz / n), frame)
        rec.set(gl, "energy", 12.0 * min(n, 30), frame)
        if bm_em is not None:
            rec.set(bm.node_tree, 'nodes["%s"].inputs[1].default_value' % bm_em.name, bm_e0 * BLOCK_GLOW.get(ctx.shot["id"], 1.0), frame)
    ctx.set.other.append(street_fx)


def stage(ctx, shot, t):
    P = poses(shot["id"], shot["t"], t)
    actors = {}
    for k, (p, emo, extra) in P.items():
        d = {"pose": p, "emotion": emo}
        d.update(extra)
        actors[k] = d
    return {"actors": actors}


# ------------------------------------------------------------------ lenses
def face(key, dy=0.0):
    def f(ctx, t):
        sh = ctx.shot
        p = poses(sh["id"], sh["t"], t).get(key)
        if p is None:
            return (0, 1.2, 0)
        q = Mo.face_point(p[0], CAST[key][1])
        return (q[0], q[1] + dy, q[2])
    return f


def mid(f1, f2, u=0.5, dy=0.0):
    return lambda ctx, t: tuple(a + (b - a) * u + (dy if i == 1 else 0) for i, (a, b) in enumerate(zip(f1(ctx, t), f2(ctx, t))))


def rocket_pt(dy):
    return lambda ctx, t: (RK[0], rocket_y(t) + dy, RK[1])


def space_pt(dy):
    return lambda ctx, t: (space_drift(t)[0], space_drift(t)[1] + dy, 0.0)


FF = (math.sin(FR_YAW), math.cos(FR_YAW))


SPACE_SHOTS = ("S15", "S16", "S17", "S18", "S19", "S20")
LENS = {  # a 24-70 zoom: wides at 24-35 mm, close-ups at 70 mm from further back (compressed, soft backgrounds)
    "S01": dict(subj=face("hA", -0.3), off=(-0.4, -0.6, 2.5), fov=mm(24), face=0.55, roll=(0, 1.5), push=0.1, fstop=4.0, sun_side=9, sun_el=11, intended=[], face_shot=["hA"], allow=["BLOCKED", "OVERLAP"]),
    "S02": dict(subj=face("hA"), off=(0.5, -0.55, 1.9), fov=mm(70), face=0.42, roll=(0, -1.2), key=0.7, sun_side=80, sun_el=24, intended=[], face_shot=["hA"]),
    "S03": dict(subj=face("hA", -0.2), off=(1.15, -0.8, 2.8), fov=mm(24), face=0.5, roll=(-1, 1.5), push=0.28, sun_side=-20, fstop=4.0, intended=[], face_shot=["hA"], allow=["FACING"]),
    "S04": dict(subj=face("hB"), off=(FF[0] * 1.9 + 0.33, -0.08, FF[1] * 1.9), fov=mm(70), face=0.42, roll=(0, -1.2), intended=[], face_shot=["hB"]),
    "S05": dict(subj=face("hA", -0.15), off=(1.16, -0.13, 2.2), fov=mm(50), face=0.42, roll=(0, 1.2), intended=[], face_shot=["hA"]),
    "S06": dict(subj=lambda ctx, t: (min(car_x(t), 1.5), 0.55, ROAD_Z), pos=(3.6, 0.35, -2.85), fov=mm(50), face=0.5, push=0.0, roll=(0, 2.0), sun_side=75, sun_el=20,
                fstop=4.0, intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN"]),
    "S07": dict(subj=face("hB"), off=(FF[0] * 1.65 - 0.4, 0.03, FF[1] * 1.65), fov=mm(70), face=0.42, roll=(0, 1.5),
                focus=rack(lambda ctx, t: (car_x(t), 0.55, ROAD_Z), face("hB"), 0.05, 0.45), intended=[], face_shot=["hB"]),
    "S08": dict(subj=face("hA"), off=(-0.32, -0.06, 1.3), fov=mm(50), face=0.4, push=0.12, roll=(0, -1.5), intended=[], face_shot=["hA"]),
    "S09": dict(subj=rocket_pt(2.4), pos=(-0.3, 1.5, 4.65), fov=mm(35), face=0.42, roll=(-1, 1.0), push=0.04, sun_side=10, sun_el=9,
                focus=rocket_pt(2.0), fstop=2.8, intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP"]),
    "S10": dict(subj=face("hB"), off=(FF[0] * 1.73 - 0.55, -0.15, FF[1] * 1.73), fov=mm(70), face=0.42, roll=(0, -1.2), intended=[], face_shot=["hB"]),
    "S11": dict(subj=rocket_pt(RF + 1.15), off=(0.85, -0.55, 4.3), fov=mm(70), face=0.42, roll=(0, 1.0), sun_side=65, sun_el=22, intended=[], face_shot=["hA", "hB"], allow=["OVERLAP"]),
    "S12": dict(subj=rocket_pt(0.35), off=(1.37, 0.1, 1.9), fov=mm(35), face=0.4, roll=(0, 2.5), sun_side=-30, fstop=2.8,
                intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP"]),
    "S13": dict(subj=face("hA"), off=(-0.55, -0.19, 1.65), fov=mm(70), face=0.42, roll=(0, -2.0), handheld=1.2, intended=[], face_shot=["hA"], allow=["OVERLAP"]),
    "S14": dict(subj=rocket_pt(2.0), pos=(2.6, 0.35, 7.3), fov=mm(28), face=0.5, push=0.0, roll=(0, 1.5), sun_side=12, sun_el=24, fstop=5.6,
                handheld=3.0, intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP"]),
    "S15": dict(subj=space_pt(RF + 0.4), off=(1.5, 6.5, 4.5), fov=mm(50), face=0.45, push=0.08, orbit=-14, roll=(-1, 1.0), fstop=5.6,
                intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP"]),
    "S16": dict(subj=face("hB"), off=(0.67, -0.15, 1.86), fov=mm(70), face=0.42, roll=(0, -1.0), key=2.5, intended=[], face_shot=["hB"], allow=["OVERLAP"]),
    "S17": dict(subj=face("hB"), off=(1.18, -0.08, 1.88), fov=mm(70), face=0.42, roll=(0, 1.0), key=2.5, intended=[], face_shot=["hB"], allow=["OVERLAP"]),
    "S18": dict(subj=lambda ctx, t: (-120.0, -70.0, 520.0), pos=(0.0, RF + 1.0, 1.35), fov=mm(50), face=0.5, push=0.0, roll=(0, 0.8), fstop=8.0, key=0.0, key_dir=(-0.24, 0.02, 0.97), fill_k=0.12,
                focus=lambda ctx, t: (-120.0, -70.0, 520.0), intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP", "LENS_IN"]),
    "S19": dict(subj=face("hA"), off=(-0.6, -0.12, 1.64), fov=mm(70), face=0.42, roll=(0, -1.0), key=2.5, intended=[], face_shot=["hA"], allow=["OVERLAP"]),
    "S20": dict(subj=space_pt(RF + 0.6), off=(-4.0, 1.6, -5.9), fov=mm(24), face=0.42, push=-0.16, roll=(0, -1.0), fstop=8.0,
                intended=[], face_shot=[], allow=["BLOCKED", "FACE_HIDDEN", "OVERLAP"]),
}
