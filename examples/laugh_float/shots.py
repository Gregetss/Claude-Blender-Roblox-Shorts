# SPDX-License-Identifier: GPL-3.0-or-later
# Blocky Shorts 2.0 example "Laugh Float". Copyright (C) 2026 the Blocky Shorts authors.
# The staging: every pose is a pure function of the shot and the time. Acting from motion.py: laugh(), floating(),
# kick(), dance(); hands placed by solving the rigid arms.
import math

import motion as Mo
import sets as SE
from motion import base, lerp, popT, sit, ss, yaw_to

GS = Mo.GRASS_SINK
SETS = {"lawn": lambda ctx: SE.Town(blades=95000, blade_area=(-5.5, 5.5, -0.85, 7.0), flowers=2600)}
# character detail pass: worn folds, strand/coil hair, collar, hems, jeans turn-ups, laces, a watch / a bracelet
DETAIL = {"hA": dict(locks=34, watch=("#3a2a20", "#f4f1e8")),
          "hB": dict(nape=True, bracelet=("#2fd0bd", "#ffffff", "#ffd23a"), thread="#e0b060")}
CAST = {"hA": ("KID_A", 1.0), "hB": ("KID_B", 1.0), "hC": ("HUMAN_C", 1.0)}
MOOD = {"lawn": "earth"}
POST = {"earth": dict(bloom=(0.9, 0.3), vignette=0.18, vig_color=(0.06, 0.04, 0.03), ca=0.006)}
# golden hour, photographed: one low sun fixed in the world (back-right of most lenses: warm rims on hair and
# shoulders, long shadows over the lawn), the sky as the fill, a weak reflector from the lens side, haze in the air,
# a film colour pipeline, a real lens (shallow focus on the subject) held by a camera operator
LOOK = dict(sun_dir=(92, 26), sun_color="#ffcb8e", sun=8.0, sun_angle=1.0, amb=0.075, bounce=0.12, bounce_color="#ffe0bf",
            sky_sat=1.1, sky_val=0.95, cloud_lit=(1.3, 1.0, 0.76, 1.0), cloud_dark=(0.5, 0.47, 0.58, 1.0),
            haze=("#ffe4c4", 0.0022, 0.6, (160.0, 40.0, 160.0)), air_end=260.0, wear=1.0, film=("AgX", "Punchy"), ev=0.15, fstop=2.8, handheld=1.0)

# the friend sits here all through the middle of the film, and the hero stands in front of her
HER = (0.6, 1.7)
HER_YAW = -0.3
FWD = (math.sin(HER_YAW), math.cos(HER_YAW))
HERO_AT = (HER[0] + FWD[0] * 0.95, HER[1] + FWD[1] * 0.95)
HERO_YAW = yaw_to(HERO_AT, HER)
# arms crossed (sulking): rigid arms raised a little and swung in so the hands meet in front of the belly
CROSS = dict(armL=0.75, armR=0.72, outL=-1.02, outR=-0.98)


def blend(p, q, u):
    """mix two poses field by field (sit -> stand)"""
    r = dict(p)
    for k, v in q.items():
        if isinstance(v, (int, float)) and isinstance(p.get(k), (int, float)):
            r[k] = lerp(p[k], v, u)
        else:
            r[k] = v if u >= 0.5 else p.get(k, v)
    return r


def hop(tau, t0, dur, h):
    u = (tau - t0) / dur
    if u < -0.35 or u > 1.3:
        return 0.0
    if u < 0:
        return -0.25 * h * math.sin(math.pi * (u + 0.35) / 0.35)
    if u <= 1:
        return h * 4 * u * (1 - u)
    return -0.2 * h * math.sin(math.pi * (u - 1) / 0.3)


def her_sitting(t, o=None):
    d = dict(CROSS)
    d.update(headPitch=0.08, pitch=0.04)
    if o:
        d.update(o)
    return sit(HER[0], HER[1], HER_YAW, d)


def grab_layout():
    """S14: she catches his hanging left hand with her raised right hand. Both face the lens (same yaw), so his
    position = hers minus (her shoulder 0.394 + his hanging hand 0.425) along the shared sideways axis, and his
    hips = hers + 0.914 (her arm up 0.405 + 0.457, his hand down 0.457 - 0.405)"""
    yaw = 0.15
    lx = (math.cos(yaw), -math.sin(yaw))
    her = (0.45, 2.0)
    him = (her[0] - 0.82 * lx[0], her[1] - 0.82 * lx[1])
    return yaw, her, him


def poses(sid, a, t):
    tau = t - a
    out = {}
    if sid in ("S01", "S02", "S03"):
        # one continuous rise across the opening (S01-S03 share the hero's clock)
        T = t
        k = ss(0.05, 0.4, T)
        p, pl = Mo.laugh(base(0.0, 2.0, 0.25, 1, None, GS), T, k, seed=0.3)
        h = 0.55 * ss(0.2, 2.4, T) + 0.12 * ss(2.4, 3.6, T)
        p = Mo.floating(p, T, h, 0.5, ss(0.2, 0.9, T))
        out["hA"] = (p, "joy", {"laugh": pl})
        if sid == "S01":
            q, ql = Mo.laugh(base(-1.15, 0.45, 0.55, 1, None, GS), T, 0.8, seed=2.0)
            out["hC"] = (Mo.floating(q, T, 1.55, 2.0), "joy", {"laugh": ql})
    elif sid == "S04":
        # a balloon over the roofs: high, tumbling slowly, arms out
        p = base(0.0, 2.0, 0.25 + 0.45 * tau, 1, dict(outL=0.45, outR=0.45, pitch=0.22 * math.sin(tau * 1.3)), GS)
        p, pl = Mo.laugh(p, t, 0.45, seed=0.3)
        p = Mo.floating(p, t, 1.9 + 0.22 * tau, 0.5)
        out["hA"] = (p, "happy", {"laugh": pl * 0.5})
    elif sid == "S05":
        p = her_sitting(t, dict(headPitch=0.1 + 0.04 * ss(0.2, 0.9, tau), headYaw=-0.08 * ss(0.3, 1.0, tau)))
        out["hB"] = (p, "sad", {"look": (0.15, -0.35), "blinks": [(a + 0.75, 0.16)]})
    elif sid == "S06":
        glance = ss(0.45, 0.75, tau)
        out["hB"] = (her_sitting(t, dict(headPitch=0.1 - 0.32 * glance, headYaw=0.25 * glance)), "sad", {"look": (0.3 * glance, 0.6 * glance)})
        p, pl = Mo.laugh(base(-0.55, 1.25, 0.4, 1, None, GS), t, 0.6, seed=0.3)
        out["hA"] = (Mo.floating(p, t, 1.35, 0.5), "joy", {"laugh": pl})
        q, ql = Mo.laugh(base(1.7, -0.1, -0.3, 1, None, GS), t, 0.7, seed=2.0)
        out["hC"] = (Mo.floating(q, t, 2.25, 2.0), "joy", {"laugh": ql})
    elif sid == "S07":
        land = ss(0.0, 0.7, tau)
        rub = math.sin(tau * 14) * ss(0.65, 0.8, tau)
        o = dict(armL=lerp(0.3, 0.95, ss(0.55, 0.8, tau)) + 0.05 * rub, armR=lerp(0.3, 0.95, ss(0.55, 0.8, tau)) - 0.05 * rub,
                 outL=lerp(0.2, -0.75, ss(0.55, 0.8, tau)), outR=lerp(0.2, -0.75, ss(0.55, 0.8, tau)), headPitch=-0.05)
        p = base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, o, GS)
        p = Mo.floating(p, t, 0.85 * (1 - land), 0.5, 1 - land)
        p["y"] += hop(tau, 0.62, 0.18, 0.025) - 0.03 * math.exp(-max(0.0, tau - 0.7) * 12) * (tau > 0.7)
        out["hA"] = (p, "happy" if tau < 0.6 else "sly", {"arm_springs": tau < 0.5})
        out["hB"] = (her_sitting(t, dict(headPitch=-0.12 + 0.1 * land)), "sad", {})
    elif sid == "S08":
        # faces: the head wobbles from one silly face to the next on a beat
        beat = int(tau / 0.22)
        emo = ("sly", "shock", "curious", "sly")[min(beat, 3)]
        p = base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, dict(headYaw=0.18 * math.sin(tau * 9), headPitch=0.08 * math.sin(tau * 13 + 1),
                                                         sway=0.06 * math.sin(tau * 9 + 0.5), armL=0.4, armR=0.4, outL=0.3, outR=0.3), GS)
        out["hA"] = (p, emo, {"look": (0.6 * math.sin(tau * 11), 0.3 * math.cos(tau * 7))})
        out["hB"] = (her_sitting(t), "sad", {})
    elif sid == "S09":
        # a joke: big presenting arms, a lean in, the punchline with both arms out
        punch = popT(tau, 0.3, 0.4)
        p = base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, dict(armL=lerp(0.6, 1.9, punch), armR=lerp(1.2, 1.9, punch) + 0.25 * math.sin(tau * 8) * (1 - punch),
                                                         outL=lerp(0.1, 0.75, punch), outR=lerp(0.2, 0.75, punch), pitch=0.08 - 0.12 * punch,
                                                         headPitch=-0.1 * punch, headYaw=0.1 * math.sin(tau * 6)), GS)
        out["hA"] = (p, "happy" if tau < 0.3 else "joy", {})
        out["hB"] = (her_sitting(t, dict(headYaw=-0.06)), "sad", {"blinks": [(a + 0.45, 0.14)]})
    elif sid == "S10":
        p = Mo.dance(base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, None, GS), t, a, 1.0, 120, spin_at=a + 0.45)
        out["hA"] = (p, "joy", {"arm_springs": False})
        out["hB"] = (her_sitting(t), "sad", {})
    elif sid == "S11":
        # nothing: her flat face and a slow blink; he freezes mid-move, then his arms drop
        drop = ss(0.45, 0.85, tau)
        frozen = Mo.dance(base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, None, GS), a, a - 0.31, 1.0, 120)
        frozen = blend(frozen, base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, dict(pitch=0.12, headPitch=0.25), GS), drop)
        out["hA"] = (frozen, "shock" if drop < 0.5 else "sad", {})
        out["hB"] = (her_sitting(t, dict(headPitch=0.05, headYaw=0.5 * ss(0.0, 0.35, tau))), "sad", {"blinks": [(a + 0.3, 0.22)], "look": (0.3, 0.0)})
    elif sid == "S12":
        # he laughs at his own flop, so hard he lifts off
        k = ss(0.0, 0.35, tau)
        p, pl = Mo.laugh(base(HERO_AT[0], HERO_AT[1], HERO_YAW, 1, dict(armL=0.55, armR=0.55, outL=-0.55, outR=-0.55, pitch=0.1), GS), t, k, 5.6, 0.3)
        p = Mo.floating(p, t, 0.55 * ss(0.35, 1.4, tau) ** 1.3, 0.5, ss(0.3, 0.8, tau))
        out["hA"] = (p, "joy", {"laugh": pl, "arm_springs": False})
        out["hB"] = (her_sitting(t, dict(headPitch=0.1 - 0.25 * ss(0.6, 1.2, tau))), "sad" if tau < 0.8 else "curious", {})
    elif sid == "S13":
        # he rises away, kicking (panic); she scrambles to her feet looking up
        up = ss(0.0, 1.3, tau)
        p = base(HERO_AT[0] - 0.1 * up, HERO_AT[1] + 0.35 * up, HERO_YAW, 1, dict(armL=lerp(0.6, 2.4, ss(0.1, 0.5, tau)), armR=lerp(0.6, 2.2, ss(0.15, 0.55, tau)),
                                                                             outL=0.35, outR=0.35, headPitch=0.25), GS)
        p = Mo.kick(Mo.floating(p, t, 0.6 + 1.15 * up, 0.5), t, 1.0)
        out["hA"] = (p, "shock", {"arm_springs": False})
        stand = ss(0.15, 0.6, tau)
        q = blend(her_sitting(t), base(HER[0], HER[1], HER_YAW, 1, dict(headPitch=-0.45, armL=0.25, armR=0.35, outL=0.22, outR=0.25), GS), stand)
        out["hB"] = (q, "shock", {"look": (0.0, 0.8)})
    elif sid == "S14":
        yaw, her, him = grab_layout()
        apex = 0.42
        # she dips and leaps; at the top of the leap her hand closes on his and they hang there together
        if tau < apex:
            hy = hop(tau, 0.0, 2 * apex, 0.3) if tau >= 0 else 0.0
            reach = ss(0.0, apex * 0.9, tau)
        else:
            hy = 0.3 - 0.06 * ss(apex, apex + 0.25, tau) + 0.32 * ss(apex + 0.25, 1.4, tau) + 0.02 * math.sin((tau - apex) * 3.0)
            reach = 1.0
        qb = base(her[0], her[1], yaw, 1, dict(armR=lerp(1.2, math.pi, reach), outR=0.0, armL=lerp(0.6, 1.4, reach), outL=0.35, headPitch=-0.35), GS)
        qb["y"] += hy
        if tau > apex:
            qb = Mo.kick(qb, t, 0.55 * ss(apex, apex + 0.3, tau), 2.6)
        ph = base(him[0], him[1], yaw, 1, dict(armR=1.6 + 0.5 * math.sin(tau * 9) * ss(apex, apex + 0.3, tau), outR=0.5, headPitch=0.35), GS)
        ph = Mo.kick(Mo.floating(ph, t, 0.0, 0.5, 0.6), t, 0.7 * (1 - ss(apex, apex + 0.5, tau)))
        ph["y"] = qb["y"] + 0.914 if tau >= apex else base(her[0], her[1], yaw, 1, None, GS)["y"] + 0.3 + 0.914 + 0.03 * math.sin(t * 1.4)
        ph.update(armL=0.0, outL=0.05)
        out["hB"] = (qb, "shock" if tau < apex + 0.15 else "curious", {"arm_springs": False, "look": (0.0, 0.7)})
        out["hA"] = (ph, "shock" if tau < apex else "happy", {"arm_springs": False, "look": (0.0, -0.7)})
    elif sid == "S15":
        yaw, her, him = grab_layout()
        k = ss(0.25, 0.55, tau)
        rise = 0.25 * ss(0.4, 1.0, tau)
        qb = base(her[0], her[1], yaw, 1, dict(armR=math.pi, outR=0.0, armL=1.4, outL=0.35, headPitch=-0.25 + 0.1 * k), GS)
        qb, ql = Mo.laugh(qb, t, k, 5.0, 1.1)
        qb["y"] += 0.56 + 0.02 * math.sin((tau + 0.9) * 3.0) + rise
        ph = base(him[0], him[1], yaw, 1, dict(armR=1.6, outR=0.5, headPitch=0.3), GS)
        ph = Mo.floating(ph, t, 0.0, 0.5, 0.6)
        ph["y"] = qb["y"] + 0.914 - 0.016 * ql  # her laugh bounce shows in her body, not the grip
        ph.update(armL=0.0, outL=0.05)
        out["hB"] = (qb, "curious" if tau < 0.25 else "joy", {"laugh": ql, "arm_springs": False})
        out["hA"] = (ph, "happy", {"arm_springs": False})
    elif sid == "S16":
        # hand in hand: inner hands side by side (hips 1.08 m apart, inner arms raised 0.3 and out 0.12)
        cx, cz = 0.0, 1.6
        r = 1.0 + 1.9 * ss(0.0, 2.2, tau) ** 1.2
        sw = 0.05 * math.sin(tau * 1.6) + 0.12 * ss(0.4, 2.2, tau)
        pa = base(cx - 0.54, cz, sw, 1, dict(armL=0.3, outL=0.12, armR=2.5 + 0.35 * math.sin(tau * 6), outR=0.5), GS)
        pb = base(cx + 0.54, cz, sw, 1, dict(armR=0.3, outR=0.12, armL=2.6 + 0.35 * math.sin(tau * 6 + 1), outL=0.5), GS)
        pa, la = Mo.laugh(pa, t, 0.8, 5.0, 0.3)
        pb, lb = Mo.laugh(pb, t, 0.8, 5.0, 1.7)
        for p in (pa, pb):
            p["y"] += r + 0.035 * math.sin(t * 1.4)
            p["legL"] += 0.1 + 0.12 * math.sin(t * 1.9)
            p["legR"] += -0.05 + 0.12 * math.sin(t * 1.9 + 2.1)
        out["hA"] = (pa, "joy", {"laugh": la, "arm_springs": False})
        out["hB"] = (pb, "joy", {"laugh": lb, "arm_springs": False})
    return out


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


# lenses: hero face toward the friend is (sin HERO_YAW, cos HERO_YAW); reverse shots sit along it
HF = (math.sin(HERO_YAW), math.cos(HERO_YAW))
LAT = (HF[1], -HF[0])  # sideways from the hero's line of sight (his right hand side)
LENS = {
    "S01": dict(subj=face("hA", -0.25), off=(0.7, 0.1, 3.3), fov=54, face=0.42, roll=(0, 1.5), intended=[], face_shot=["hA"]),
    "S02": dict(subj=face("hA", -0.85), off=(0.5, -0.45, 2.5), fov=60, face=0.5, roll=(0, -1.5), intended=[], face_shot=["hA"]),
    "S03": dict(subj=face("hA"), off=(0.35, -0.08, 1.25), fov=48, face=0.42, roll=(0, 1.2), intended=[], face_shot=["hA"]),
    "S04": dict(subj=face("hA", -0.3), pos=(1.0, 0.55, 5.6), fov=58, face=0.42, roll=(-1, 1.5), intended=[], face_shot=["hA"]),
    "S05": dict(subj=face("hB"), off=(-0.2, 0.0, 1.25), fov=48, face=0.42, roll=(0, -1.2), intended=[], face_shot=["hB"]),
    "S06": dict(subj=mid(face("hB"), face("hA"), 0.4), off=(0.4, 0.15, 3.6), fov=56, face=0.45, roll=(0, 1.5), intended=[], face_shot=["hB"], allow=["FACE_HIDDEN"]),
    "S07": dict(subj=mid(face("hB"), face("hA"), 0.62, -0.2), off=(2.7, 0.5, 2.1), fov=56, face=0.44, roll=(0, -1.2), intended=[], face_shot=["hB"]),
    "S08": dict(subj=face("hA"), off=(HF[0] * 1.15 + 0.35, -0.02, HF[1] * 1.15 + 0.1), fov=48, face=0.42, roll=(0, 1.5), intended=[], face_shot=["hA"]),
    "S09": dict(subj=face("hA", -0.3), off=(HF[0] * 2.0 + 0.7, 0.15, HF[1] * 2.0 + 0.2), fov=54, face=0.4, roll=(0, -1.0), intended=[], face_shot=["hA"], allow=["BLOCKED"]),
    "S10": dict(subj=face("hA", -0.45), off=(HF[0] * 2.2 + LAT[0] * 2.4, 0.75, HF[1] * 2.2 + LAT[1] * 2.4), fov=56, face=0.4, roll=(0, 1.5), intended=[], face_shot=[], allow=["BLOCKED"]),
    "S11": dict(subj=face("hB"), off=(1.1, 0.05, 0.7), fov=40, face=0.42, roll=(0, -1.0), intended=[], face_shot=["hB"]),
    "S12": dict(subj=face("hA", -0.15), off=(HF[0] * 1.9 + LAT[0] * 0.75, -0.15, HF[1] * 1.9 + LAT[1] * 0.75), fov=52, face=0.42, roll=(0, 1.5), intended=[], face_shot=["hA"], allow=["BLOCKED"]),
    "S13": dict(subj=face("hA"), pos=(HER[0] - FWD[0] * 1.7 + FWD[1] * 1.15, 0.55, HER[1] - FWD[1] * 1.7 - FWD[0] * 1.15), fov=56, face=0.38, roll=(1, -1.5), intended=[], face_shot=[], allow=["BLOCKED", "LENS_IN"]),
    "S14": dict(subj=mid(face("hB"), face("hA"), 0.5, -0.1), off=(0.35, -0.15, 3.6), fov=56, face=0.45, roll=(0, 1.2), intended=[], face_shot=["hB", "hA"], allow=["OVERLAP"]),
    "S15": dict(subj=face("hB"), off=(0.3, -0.1, 1.25), fov=48, face=0.45, roll=(0, -1.2), intended=[], face_shot=["hB"], allow=["OVERLAP"]),
    "S16": dict(subj=mid(face("hA"), face("hB"), 0.5, -0.25), pos=(0.7, 0.3, 5.6), fov=58, face=0.4, push=0.05, roll=(-1, 1.5), intended=[], face_shot=["hA", "hB"], allow=["OVERLAP"]),
}


Y0 = Mo.pose()["y"]


def seeds(t):
    """dandelion seeds adrift in the warm air (in this world they float too): slow, rising, bobbing, wrapping"""
    pts = []
    for i in range(50):
        sd = 4000 + i * 5
        x = -5.0 + ((10.0 * Mo.h01(sd) + 0.22 * t) % 10.0)
        y = 0.25 + ((3.6 * Mo.h01(sd + 1) + 0.05 * t) % 3.6) + 0.06 * math.sin(t * 0.9 + sd)
        z = -2.2 + 7.5 * Mo.h01(sd + 2) + 0.08 * math.sin(t * 0.6 + sd * 0.3)
        a = 0.85 * min(1.0, 4 * (y - 0.25), 4 * (3.85 - y))
        pts.append(dict(p=(x, y, z), size=0.008 * (0.7 + 0.6 * Mo.h01(sd + 3)), a=0.3 * a, c=(1.0, 0.95, 0.85)))
    return pts


def _wing_mesh(side, key):
    """one butterfly wing (a fore and a hind lobe) in the horizontal plane, hinged on the body axis (+z = forward)"""
    import bpy
    import bmesh
    me = bpy.data.meshes.get(key)
    if me:
        return me
    pts = [(0.0, 0.008), (0.018, 0.026), (0.036, 0.024), (0.042, 0.01), (0.034, -0.002), (0.038, -0.016),
           (0.026, -0.03), (0.012, -0.026), (0.0, -0.01)]
    bm = bmesh.new()
    vs = [bm.verts.new((side * x, 0.0, z)) for x, z in pts]
    bm.faces.new(vs if side > 0 else list(reversed(vs)))
    me = bpy.data.meshes.new(key)
    bm.to_mesh(me)
    bm.free()
    return me


BUTTERFLIES = (("#f08a24", (0.2, 0.75, 1.4), 1.0, 0.3), ("#f6f2e4", (1.4, 0.55, 2.6), 0.8, 2.1), ("#f2c230", (-0.8, 0.9, 0.9), 1.2, 4.0))


def butterfly_at(c, r, ph, t):
    """an erratic flutter path: a slow loop, a figure-eight wobble, bobbing up and down with each beat"""
    u = t * 0.55 + ph
    x = c[0] + r * math.sin(u) + 0.18 * math.sin(u * 3.1 + ph)
    z = c[2] + 0.7 * r * math.sin(u * 0.8 + 1.0) + 0.15 * math.cos(u * 2.7)
    y = c[1] + 0.22 * math.sin(u * 1.7 + ph) + 0.03 * math.sin(t * 2 * math.pi * 7.0 + ph)
    return (x, y, z)


def setup(ctx):
    import core
    import fx
    import mats
    # (v3) no drifting seeds: at this size they read as snow or dust on the lens, not as fluff
    # butterflies over the lawn: life in the foreground (wings flap ~7 Hz, motion blur smears them like a real lens)
    flies = []
    for i, (col, c, r, ph) in enumerate(BUTTERFLIES):
        m = mats.plastic(col, rough=0.55, cc=0.0, micro=False)
        body = core.node(f"lf_bf{i}", ctx.set.root)
        import geo
        core.mesh(f"lf_bfb{i}", geo.rbox(0.006, 0.006, 0.03, 0.002), mats.plastic("#2a2220", rough=0.6, cc=0.0, micro=False), body)
        hr = core.node(f"lf_bfhr{i}", body)
        hl = core.node(f"lf_bfhl{i}", body)
        core.mesh(f"lf_bfwr{i}", _wing_mesh(1, "bfwing_r"), m, hr)
        core.mesh(f"lf_bfwl{i}", _wing_mesh(-1, "bfwing_l"), m, hl)
        flies.append((body, hr, hl, c, r, ph))

    def fly(rec, frame, t):
        for body, hr, hl, c, r, ph in flies:
            p0 = butterfly_at(c, r, ph, t)
            p1 = butterfly_at(c, r, ph, t + 0.05)
            yaw = math.atan2(p1[0] - p0[0], p1[2] - p0[2])
            rec.set(body, "location", p0, frame)
            rec.set(body, "rotation_euler", (-0.25, yaw, 0.0), frame)
            a = 0.25 + 0.85 * (0.5 + 0.5 * math.sin(t * 2 * math.pi * 7.0 + ph))
            rec.set(hr, "rotation_euler", (0.0, 0.0, a), frame)
            rec.set(hl, "rotation_euler", (0.0, 0.0, -a), frame)
    ctx.set.other.append(fly)


def stage(ctx, shot, t):
    P = poses(shot["id"], shot["t"], t)
    actors = {}
    for k, (p, emo, extra) in P.items():
        d = {"pose": p, "emotion": emo}
        # off the ground: the limbs hang free and trail the body's motion (motion.human air)
        d["air"] = Mo.clamp((p["y"] - Y0 - 0.15) / 0.3)
        d.update(extra)
        actors[k] = d
    return {"actors": actors}
