# SPDX-License-Identifier: GPL-3.0-or-later
# Blocky Shorts 2.0. Copyright (C) 2026 the Blocky Shorts authors.
# The template's staging (runs inside Blender through blender/render_plan.py). Copy this file for a new Short.
import math

import motion as Mo
import sets as SE

SETS = {"store": lambda ctx: SE.Store()}
CAST = {"kid": ("KID", 1.0), "dad": ("DAD", Mo.SCALE["dad"])}
MOOD = {"store": "store"}


def _poses(t):
    kid = Mo.walk(0.32, -2.1, 0.08, t, 0.0, 0.42, 1.0)
    dad = Mo.walk(-0.5, -2.75, 0.06, t, 0.0, 0.42, Mo.SCALE["dad"])
    return kid, dad


def face(key):
    def f(ctx, t):
        kid, dad = _poses(t)
        return Mo.face_point(kid, 1.0) if key == "kid" else Mo.face_point(dad, Mo.SCALE["dad"])
    return f


def mid(ctx, t):
    a, b = face("kid")(ctx, t), face("dad")(ctx, t)
    return tuple(a[i] + (b[i] - a[i]) * 0.35 for i in range(3))


LENS = {
    "S01": dict(subj=mid, off=(0.05, 0.35, 4.9), fov=52, face=0.36, roll=(0, 1.5), face_shot=["kid"]),
    "S02": dict(subj=face("kid"), off=(0.45, -0.12, 1.25), fov=50, face=0.42, roll=(0, -1.5), intended=[], face_shot=["kid"]),
    "S03": dict(subj=face("dad"), off=(-0.42, -0.1, 1.45), fov=48, face=0.42, roll=(0, 1.0), intended=[], face_shot=["dad"]),
}


def stage(ctx, shot, t):
    kid, dad = _poses(t)
    sid = shot["id"]
    ke = "happy"
    de = "happy"
    if sid == "S02":
        ke = "curious" if t < 2.15 else "joy"
        kid["headPitch"] -= 0.15
    if sid == "S03":
        de = "shock"
        u = Mo.popT(t - shot["t"], 0.1, 0.8)
        dad["ant"] = u
        dad["armR"] = Mo.lerp(dad["armR"], 1.1, u)  # the arm away from the kid (left would go through his jetpack)
        dad["outR"] = Mo.lerp(dad["outR"], 0.5, u)
    return {"actors": {"kid": {"pose": kid, "emotion": ke}, "dad": {"pose": dad, "emotion": de}}}
