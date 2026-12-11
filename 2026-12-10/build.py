import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
NAVY = (1, 28, 67); WHITE = (255, 255, 255); GOLD = (245, 196, 76); RED = (220, 38, 38)
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SX0, SX1, SY0, SY1 = 192, 888, 290, 1250
MAXW = 640  # inner width with margin so 1.03 punch-in stays inside the safe box
HERE = os.path.dirname(os.path.abspath(__file__))
ENDCARD = Image.open(sys.argv[1]).convert("RGB").resize((W, H))
AUDIO_LEN = 41.72
TOTAL = 42.7
boxes = []  # (scene, bbox) for safe-area check

def font(s): return ImageFont.truetype(FB, s)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def block(d, text, size, cy, color, tag):
    f = font(size); lines = wrap(d, text, f, MAXW); lh = int(size * 1.18)
    y0 = cy - lh * (len(lines) - 1) / 2
    for i, ln in enumerate(lines):
        y = y0 + i * lh
        d.text((W / 2, y), ln, font=f, fill=color, anchor="mm")
        boxes.append((tag, d.textbbox((W / 2, y), ln, font=f, anchor="mm")))

def pill(d, text, size, cy, bg, fg, tag, padx=48, pady=26):
    f = font(size); bb = d.textbbox((W / 2, cy), text, font=f, anchor="mm")
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    r = (W / 2 - tw / 2 - padx, cy - th / 2 - pady, W / 2 + tw / 2 + padx, cy + th / 2 + pady)
    d.rounded_rectangle(r, radius=(r[3] - r[1]) / 2, fill=bg)
    d.text((W / 2, cy), text, font=f, fill=fg, anchor="mm")
    boxes.append((tag, tuple(int(v) for v in r)))

def circle_date(d, cx, cy, label, day, tag):
    f = font(40); d.text((cx, cy - 150), label, font=f, fill=WHITE, anchor="mm")
    boxes.append((tag, d.textbbox((cx, cy - 150), label, font=f, anchor="mm")))
    R = 95; d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GOLD, width=10)
    d.text((cx, cy), day, font=font(64), fill=WHITE, anchor="mm")
    boxes.append((tag, (cx - R, cy - R, cx + R, cy + R)))

def red_check(d, cx, cy):
    d.line([(cx - 45, cy), (cx - 12, cy + 38), (cx + 55, cy - 45)], fill=RED, width=18, joint="curve")

HOOK_LEN = 0.5

def hook_card():
    img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
    block(d, "EMPLOYEE MISSED THE DEADLINE AGAIN?", 78, 640, WHITE, "HOOK")
    block(d, "Say this\u2026", 120, 960, GOLD, "HOOK")
    return img

def scene(t):
    if t < HOOK_LEN: return hook_card(), 0, 1e9
    img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
    if t < 5.85:
        s = "A"; block(d, "Your employee missed the deadline.", 76, 520, WHITE, s)
        if t >= 2.15: block(d, "Again.", 120, 720, GOLD, s)
        if t >= 3.24: block(d, "And you said nothing.", 72, 920, WHITE, s)
        if t >= 4.70: block(d, "Again.", 120, 1100, GOLD, s)
        return img, 0, 5.85
    if t < 11.07:
        s = "B"; block(d, "Tell them this:", 64, 370, WHITE, s)
        if t >= 7.05: circle_date(d, 370, 680, "DUE", "TUE", s)
        if t >= 8.58:
            circle_date(d, 710, 680, "CAME IN", "THU", s); red_check(d, 820, 790)
        if t >= 10.0:
            r = (232, 960, 848, 1120); d.rounded_rectangle(r, radius=40, fill=WHITE)
            d.polygon([(330, 1118), (380, 1118), (310, 1170)], fill=WHITE)
            boxes.append((s, r))
            d.text((540, 1040), "“What happened?”", font=font(64), fill=NAVY, anchor="mm")
        return img, 5.85, 11.07
    if t < 13.52:
        s = "C"; block(d, "Then stop talking.", 84, 620, WHITE, s)
        if t >= 12.37: block(d, "Listen.", 150, 860, GOLD, s)
        return img, 11.07, 13.52
    if t < 20.57:
        s = "D"; block(d, "Then say:", 64, 370, WHITE, s)
        if t >= 14.49:
            r = (212, 450, 868, 930); d.rounded_rectangle(r, radius=36, fill=WHITE); boxes.append((s, r))
            parts = ["“From now on,"]
            if t >= 15.41: parts.append("if a date is at risk,")
            if t >= 16.67: parts.append("I hear about it 24-48 hours in advance.”")
            f = font(58); y = 520
            for p in parts:
                for ln in wrap(d, p, f, 580):
                    d.text((540, y), ln, font=f, fill=NAVY, anchor="mm"); y += 70
        if t >= 19.76: pill(d, "Deal?", 84, 1080, GOLD, NAVY, s)
        return img, 13.52, 20.57
    if t < 21.71:
        s = "E"; block(d, "Two lines.", 130, 760, GOLD, s); return img, 20.57, 21.71
    if t < 24.74:
        s = "F"; block(d, "So why didn't you say this the first time they missed?", 78, 760, WHITE, s)
        return img, 21.71, 24.74
    if t < 29.24:
        s = "G"; block(d, "Because skipping it felt kind.", 80, 600, WHITE, s)
        if t >= 26.92: block(d, "And it made your anxiety go away.", 80, 920, GOLD, s)
        return img, 24.74, 29.24
    if t < 33.46:
        s = "H"; pill(d, "Hidden fear pattern", 56, 560, GOLD, NAVY, s, padx=36)
        if t >= 30.76:
            block(d, "family beliefs", 72, 800, WHITE, s); block(d, "+", 90, 910, GOLD, s)
            block(d, "survival instincts", 72, 1020, WHITE, s)
        return img, 29.24, 33.46
    if t < 36.55:
        s = "I"; block(d, "These small moments are what keeps your business stuck.", 80, 760, WHITE, s)
        return img, 33.46, 36.55
    return None, 36.55, TOTAL

def punch(img, t, a, b):
    z = 1.0 + 0.03 * min(1, (t - a) / max(0.01, b - a))
    nw, nh = int(W * z), int(H * z)
    big = img.resize((nw, nh), Image.LANCZOS)
    l, tp = (nw - W) // 2, (nh - H) // 2
    return big.crop((l, tp, l + W, tp + H))

out = os.path.join(HERE, "missed-deadline.mp4")
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
    "-r", str(FPS), "-i", "-", "-i", os.path.join(HERE, "voice.mp3"), "-af", f"apad=whole_dur={TOTAL}",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    "-ar", "48000", "-t", str(TOTAL), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for i in range(N):
    t = i / FPS
    img, a, b = scene(t)
    frame = ENDCARD if img is None else punch(img, t, a, b)
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait()

# cover = frame with both "Again." lines
cov = hook_card(); cov.save(os.path.join(HERE, "missed-deadline-cover.jpg"), quality=92)

# safe-area check (pre-zoom boxes; zoom max 1.03 checked by scaling about the center)
bad = []
for tag, (x0, y0, x1, y1) in set(boxes):
    zx0 = 540 - (540 - x0) * 1.03; zx1 = 540 + (x1 - 540) * 1.03
    zy0 = 960 - (960 - y0) * 1.03; zy1 = 960 + (y1 - 960) * 1.03
    if zx0 < SX0 or zx1 > SX1 or zy0 < SY0 or zy1 > SY1: bad.append((tag, (int(zx0), int(zy0), int(zx1), int(zy1))))
print("boxes", len(set(boxes)), "violations", bad)
