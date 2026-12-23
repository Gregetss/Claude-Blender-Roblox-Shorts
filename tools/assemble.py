# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
# Mastering loop and QA adapted from Inkwell Boulevard 1.0.2 (code/tools/assemble.py), released under MIT by its
# copyright holder for this skill.
"""Assemble a rendered plan into the Short: frames in plan order (hard cuts), pop captions, voice + optional sound
(SFX on the cuts, a ducked music bed: only files you hold a licence for), mastered to -14 LUFS / <= -1 dBTP, h264
1080x1920 30 fps, then QA (out/qa.json) and a shot sheet.

    python tools/assemble.py <project> <preset> [--voice vo/voice.wav] [--music bed.wav] [--sfx whoosh.wav]
                             [--name short] [--silent] [--no-captions] [--grain 5] [--fade-out 0.8]
<preset> is the renders folder: draft, final, or a name given to render.py --out (final2...).
Writes <project>/out/<name>_<preset>.mp4, out/qa.json, out/captions.ass, out/<name>_<preset>_shots.jpg."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import captions as CAP  # noqa: E402
import common  # noqa: E402

FFMPEG = shutil.which("ffmpeg") or "ffmpeg"
FFPROBE = shutil.which("ffprobe") or "ffprobe"
TARGET_I, TARGET_TP = -14.0, -1.0


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise SystemExit(f"command failed: {' '.join(cmd[:6])} ...\n{r.stderr[-1500:]}")
    return r


def loudness(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", txt)
    return (float(i[-1]) if i else None), (float(tp[-1]) if tp else None)


def master(src, dst, passes=8):
    """gain + true-peak limiter, re-measured until -14 +-0.3 LUFS and <= -1 dBTP (word timings stay valid)"""
    gain, ceil = 0.0, -1.2
    cur = src
    for k in range(1, passes + 1):
        i_, tp = loudness(cur if k == 1 else dst)
        if i_ is None:
            raise SystemExit("could not measure loudness")
        if k > 1 and abs(i_ - TARGET_I) <= 0.3 and tp <= TARGET_TP:
            print(f"master: {i_:.2f} LUFS, {tp:.2f} dBTP after {k - 1} pass(es)")
            return i_, tp
        gain += TARGET_I - i_
        if k > 1 and tp > TARGET_TP:
            ceil -= 0.3
        lim = 10 ** (ceil / 20)
        run([FFMPEG, "-y", "-hide_banner", "-i", src, "-af",
             f"volume={gain:.3f}dB,alimiter=limit={lim:.4f}:attack=2:release=60:level=disabled,aresample=48000", "-c:a", "pcm_s24le", dst])
    i_, tp = loudness(dst)
    print(f"master: {i_:.2f} LUFS, {tp:.2f} dBTP (pass limit)")
    return i_, tp


def frames_list(proj, preset, plan):
    rd = os.path.join(proj, "renders", preset)
    out = []
    for s in plan["shots"]:
        for f in range(s["f0"], s["f1"] + 1):
            for ext in (".png", ".jpg"):
                p = os.path.join(rd, s["id"], f"{f:05d}{ext}")
                if os.path.exists(p):
                    out.append(p)
                    break
            else:
                raise SystemExit(f"missing frame {f} of {s['id']} in {rd}")
    return out


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    proj, preset = os.path.abspath(a[0]), a[1]
    opt = {}
    i = 2
    while i < len(a):
        if a[i] in ("--silent", "--no-captions"):
            opt[a[i][2:]] = True
            i += 1
        else:
            opt[a[i][2:]] = a[i + 1]
            i += 2
    plan = json.load(open(os.path.join(proj, "plan", "plan.json"), encoding="utf-8"))
    name = opt.get("name", "short")
    od = os.path.join(proj, "out")
    os.makedirs(od, exist_ok=True)
    fl = frames_list(proj, preset, plan)
    tmp = tempfile.mkdtemp(prefix="blocky_asm_")
    # an image sequence (hard links, copies as a fallback): the concat demuxer with per-file durations duplicated the
    # first frame under -r 30, so every cut landed one frame late
    seq = os.path.join(tmp, "seq")
    os.makedirs(seq)
    ext = os.path.splitext(fl[0])[1]
    if any(os.path.splitext(p)[1] != ext for p in fl):
        raise SystemExit("mixed frame formats in one render: re-render the shots with one preset")
    for i, p in enumerate(fl):
        d = os.path.join(seq, f"{i:06d}{ext}")
        try:
            os.link(p, d)
        except OSError:
            shutil.copyfile(p, d)
    vf = ["scale=1080:1920:flags=lanczos"]
    if opt.get("grain"):  # fine moving film grain (luma only); 4-6 reads as a camera, more reads as noise
        vf.append(f"noise=c0s={int(opt['grain'])}:c0f=t+u")
    if not opt.get("no-captions"):
        assp = os.path.join(od, "captions.ass")
        until = (plan["last_word_end"] + 0.35) if plan.get("last_word_end") else None
        open(assp, "w", encoding="utf-8").write(CAP.ass(plan["chunks"], until))
        fonts = os.path.join(common.SKILL, "assets", "fonts").replace("\\", "/").replace(":", "\\:")
        vf.append(f"ass='{assp.replace(chr(92), '/').replace(':', chr(92) + ':')}':fontsdir='{fonts}'")
    if opt.get("fade-out"):  # a film ending: the last seconds fade to black (captions included)
        fo = float(opt["fade-out"])
        vf.append(f"fade=t=out:st={max(0.0, len(fl) / 30.0 - fo):.3f}:d={fo:.3f}")
    vf.append("format=yuv420p")
    pic = os.path.join(tmp, "pic.mp4")
    run([FFMPEG, "-y", "-hide_banner", "-framerate", "30", "-start_number", "0", "-i", os.path.join(seq, f"%06d{ext}"), "-vf", ",".join(vf),
         "-r", "30", "-frames:v", str(len(fl)),
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-an", pic])
    out = os.path.join(od, f"{name}_{preset}.mp4")
    loud = (None, None)
    if opt.get("silent") or not opt.get("voice"):
        run([FFMPEG, "-y", "-hide_banner", "-i", pic, "-c:v", "copy", "-an", "-movflags", "+faststart", "-map_metadata", "-1", out])
    else:
        voice = os.path.join(proj, opt["voice"]) if not os.path.isabs(opt["voice"]) else opt["voice"]
        mix = os.path.join(tmp, "mix.wav")
        ins = ["-i", voice]
        fc = "[0:a]aresample=48000,aformat=channel_layouts=stereo[v]"
        last = "[v]"
        k = 1
        if opt.get("sfx"):
            # a whoosh on every cut but the first (the user's own licensed file)
            cuts = [s["t"] for s in plan["shots"][1:]]
            for c in cuts:
                ins += ["-i", opt["sfx"]]
            parts = []
            for j, c in enumerate(cuts):
                fc += f";[{k + j}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-16dB,adelay={int(max(0, c - 0.08) * 1000)}|{int(max(0, c - 0.08) * 1000)}[s{j}]"
                parts.append(f"[s{j}]")
            fc += f";{last}{''.join(parts)}amix=inputs={len(cuts) + 1}:normalize=0[vs]"
            last = "[vs]"
            k += len(cuts)
        if opt.get("music"):
            ins += ["-i", opt["music"]]
            fc += (f";[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-20dB,atrim=0:{plan['duration']}[m];"
                   f"[m]{last}sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];{last}[md]amix=inputs=2:normalize=0[out]")
            last = "[out]"
        # pad with silence to the picture's length: a voice that ends before the picture's tail would otherwise cut the
        # film short at the mux (-shortest) and fail the frame count
        fc += f";{last}apad[padded]"
        last = "[padded]"
        run([FFMPEG, "-y", "-hide_banner"] + ins + ["-filter_complex", fc, "-map", last, "-t", f"{plan['duration']}", "-c:a", "pcm_s24le", mix])
        mm = os.path.join(tmp, "master.wav")
        loud = master(mix, mm)
        run([FFMPEG, "-y", "-hide_banner", "-i", pic, "-i", mm, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
             "-shortest", "-movflags", "+faststart", "-map_metadata", "-1", out])
    qa = check(out, plan, loud)
    json.dump(qa, open(os.path.join(od, "qa.json"), "w"), indent=1)
    sheet = os.path.join(od, f"{name}_{preset}_shots.jpg")
    if os.path.exists(sheet):
        os.remove(sheet)
    subprocess.run([sys.executable, os.path.join(common.TOOLS, "shot_sheet.py"), out, sheet], capture_output=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print("QA", "PASS" if qa["pass"] else "FAIL", json.dumps(qa["checks"]))
    print("wrote", out)


def check(path, plan, loud):
    pr = json.loads(run([FFPROBE, "-v", "error", "-count_frames", "-show_streams", "-of", "json", path]).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    n = int(v.get("nb_read_frames", 0))
    fr = v["r_frame_rate"].split("/")
    fps = float(fr[0]) / float(fr[1])
    words = plan.get("words") or []
    cut_err = []
    for s in plan["shots"][1:]:
        if s.get("word") and words:
            wt = min((abs(w[1] - s["t"]) for w in words), default=0)
            cut_err.append(round(wt * 30, 2))
    c = {
        "size_1080x1920": (v["width"], v["height"]) == (1080, 1920),
        "fps_30": abs(fps - 30) < 0.01,
        "frames_match_plan": abs(n - plan["frames"]) <= 1,
        "cuts_on_words": all(e <= 1.0 for e in cut_err) if cut_err else True,
    }
    if a:
        i_, tp = loud if loud[0] is not None else loudness(path)
        c["loudness_-14"] = i_ is not None and abs(i_ - TARGET_I) <= 0.5
        c["true_peak_-1"] = tp is not None and tp <= TARGET_TP + 0.05
    else:
        i_, tp = None, None
    return {"file": os.path.basename(path), "frames": n, "fps": fps, "duration": round(n / fps, 3), "lufs": i_, "dbtp": tp,
            "cut_frame_errors": cut_err, "checks": c, "pass": all(c.values())}


if __name__ == "__main__":
    main()
