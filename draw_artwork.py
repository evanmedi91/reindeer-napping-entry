# One wordless picture, drawn with Pillow at 2x and downscaled to
# exactly 1024x1024: a reindeer fast asleep in the snow, harness half
# on and trailing loose, blanket over its back, nightcap on one
# antler, dreaming of a carrot -- while Santa stands arms-crossed
# beside the loaded sleigh, one boot tapping, an alarm clock ringing
# ignored in the snow. No text anywhere; the gag is all in the scene.
import math
import os
import random

from PIL import Image, ImageDraw

S = 2  # supersample factor; final image is 1024x1024
W = H = 1024 * S


def sc(points):
    return [(x * S, y * S) for x, y in points]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def draw_scene():
    img = Image.new("RGB", (W, H), (16, 28, 64))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(1224)

    # --- night sky gradient, stars, moon ---
    for y in range(0, 700 * S, 4):
        t = y / (700 * S)
        d.rectangle([0, y, W, y + 4],
                    fill=(int(14 + 34 * t), int(26 + 44 * t),
                          int(64 + 52 * t)))
    for _ in range(220):
        x, y = rng.uniform(0, 1024), rng.uniform(0, 560)
        r = rng.uniform(1.2, 3.2)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 246, 214, 220))
    d.ellipse(box(812, 58, 946, 192), fill=(250, 238, 196))       # moon
    d.ellipse(box(838, 84, 874, 120), fill=(236, 220, 172))
    d.ellipse(box(884, 128, 912, 156), fill=(236, 220, 172))
    d.ellipse(box(800, 46, 958, 204), outline=(250, 238, 196, 70),
              width=10 * S)

    # --- distant pines and snowy ground ---
    for x in range(-40, 1080, 64):
        h = 120 + 60 * math.sin(x * 0.7) ** 2 + rng.uniform(0, 40)
        base = 716
        for i, wdt in enumerate((58, 44, 30)):
            yy = base - h * (0.38 * i)
            d.polygon(sc([(x - wdt, yy), (x + wdt, yy),
                          (x, yy - h * 0.46)]), fill=(18, 52, 58))
        d.polygon(sc([(x - 12, base - h * 1.08), (x + 12, base - h * 1.08),
                      (x, base - h * 1.28)]), fill=(232, 240, 248))
    d.rectangle(box(0, 700, 1024, 1024), fill=(226, 236, 248))
    for cx, cy, rx, ry in [(150, 760, 340, 70), (640, 800, 420, 84),
                           (980, 748, 300, 62), (330, 960, 520, 110),
                           (880, 980, 420, 100)]:
        d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
                  fill=(240, 246, 252))
    d.ellipse(box(120, 880, 700, 946), fill=(198, 214, 236))  # reindeer shadow
    d.ellipse(box(700, 884, 1010, 940), fill=(198, 214, 236))  # sleigh shadow

    # --- the loaded sleigh (right) ---
    d.line(sc([(742, 884), (1006, 884)]), fill=(120, 72, 40), width=12 * S)
    d.arc(box(716, 820, 800, 900), 90, 270, fill=(120, 72, 40), width=12 * S)
    d.polygon(sc([(760, 884), (792, 806), (986, 806), (1002, 884)]),
              fill=(178, 34, 44))
    d.polygon(sc([(760, 884), (792, 806), (830, 806), (806, 884)]),
              fill=(146, 26, 38))
    d.rectangle(box(786, 792, 992, 818), fill=(212, 160, 52))  # gold trim
    gifts = [(806, 716, 872, 796, (38, 128, 92)), (866, 690, 942, 796,
             (52, 96, 178)), (930, 726, 986, 796, (214, 128, 40)),
             (838, 652, 906, 716, (150, 60, 140))]
    for x0, y0, x1, y1, col in gifts:
        d.rectangle(box(x0, y0, x1, y1), fill=col)
        d.rectangle(box((x0 + x1) / 2 - 7, y0, (x0 + x1) / 2 + 7, y1),
                    fill=(250, 220, 120))
        d.rectangle(box(x0, (y0 + y1) / 2 - 7, x1, (y0 + y1) / 2 + 7),
                    fill=(250, 220, 120))
    d.ellipse(box(700, 826, 742, 868), fill=(212, 160, 52))    # sleigh bell

    # --- Santa, arms crossed, boot tapping (centre-right) ---
    d.polygon(sc([(648, 884), (664, 742), (716, 742), (728, 884)]),
              fill=(178, 34, 44))                              # coat
    d.rectangle(box(656, 806, 722, 832), fill=(40, 34, 40))    # belt
    d.rectangle(box(678, 808, 700, 830), fill=(250, 220, 120))
    d.line(sc([(662, 884), (646, 884)]), fill=(30, 26, 30), width=20 * S)
    d.line(sc([(716, 884), (744, 862)]), fill=(30, 26, 30), width=20 * S)
    for mx, my in [(748, 842), (762, 824), (770, 852)]:        # tap motion
        d.arc(box(mx - 16, my - 16, mx + 16, my + 16), 300, 60,
              fill=(120, 140, 180), width=5 * S)
    d.ellipse(box(650, 640, 728, 724), fill=(246, 198, 160))   # face
    d.polygon(sc([(648, 692), (730, 692), (712, 790), (666, 790)]),
              fill=(248, 248, 250))                            # beard
    d.ellipse(box(676, 678, 702, 700), fill=(238, 150, 130))   # nose
    d.ellipse(box(660, 664, 676, 678), fill=(40, 34, 40))      # eyes, unimpressed
    d.ellipse(box(700, 664, 716, 678), fill=(40, 34, 40))
    d.line(sc([(656, 654), (678, 662)]), fill=(248, 248, 250), width=8 * S)
    d.line(sc([(720, 654), (698, 662)]), fill=(248, 248, 250), width=8 * S)
    d.polygon(sc([(644, 652), (734, 652), (706, 566), (668, 590)]),
              fill=(178, 34, 44))                              # hat
    d.rectangle(box(640, 640, 738, 664), fill=(248, 248, 250))
    d.ellipse(box(694, 548, 728, 582), fill=(248, 248, 250))
    d.line(sc([(660, 748), (716, 782)]), fill=(150, 28, 38), width=26 * S)
    d.line(sc([(718, 748), (662, 782)]), fill=(178, 34, 44), width=26 * S)
    d.ellipse(box(652, 736, 682, 766), fill=(248, 248, 250))   # cuffs
    d.ellipse(box(696, 736, 726, 766), fill=(248, 248, 250))
    # one raised eyebrow of pure disbelief, and a pocket watch checked twice
    d.arc(box(694, 640, 724, 664), 190, 330, fill=(248, 248, 250),
          width=7 * S)
    d.line(sc([(714, 800), (742, 838)]), fill=(212, 160, 52), width=5 * S)
    d.ellipse(box(728, 834, 764, 870), fill=(250, 248, 240),
              outline=(212, 160, 52), width=6 * S)
    d.line(sc([(746, 852), (746, 842)]), fill=(52, 44, 48), width=5 * S)
    d.line(sc([(746, 852), (756, 858)]), fill=(52, 44, 48), width=5 * S)

    # --- loose harness strap trailing from sleigh to reindeer ---
    pts = [(760 - i * 14, 838 + 34 * math.sin(i * 0.55)) for i in range(16)]
    d.line(sc(pts), fill=(120, 40, 34), width=10 * S)
    for bx, by in pts[3::4]:
        d.ellipse(box(bx - 11, by - 11, bx + 11, by + 11),
                  fill=(250, 204, 84))

    # --- the reindeer, fast asleep (left/centre) ---
    brown, dark, cream = (156, 102, 64), (116, 72, 44), (232, 206, 172)
    d.ellipse(box(210, 736, 560, 902), fill=brown)             # body
    d.ellipse(box(300, 806, 520, 902), fill=cream)             # belly
    # folded legs tucked under, hooves poking out
    for lx in (262, 452):
        d.rounded_rectangle(box(lx, 862, lx + 128, 902), 20 * S, fill=dark)
        d.rounded_rectangle(box(lx + 104, 858, lx + 146, 904), 12 * S,
                            fill=(52, 40, 36))
    # blanket over the back
    d.pieslice(box(226, 700, 566, 906), 180, 332, fill=(52, 110, 150))
    d.pieslice(box(226, 700, 566, 906), 196, 316, fill=(66, 132, 176))
    for sx, sy in [(300, 756), (392, 730), (478, 756), (348, 792),
                   (442, 794)]:
        d.ellipse(box(sx - 10, sy - 10, sx + 10, sy + 10),
                  fill=(250, 220, 120))
    # neck and head resting on a pillow
    d.polygon(sc([(238, 760), (150, 700), (196, 640), (300, 706)]), fill=brown)
    d.rounded_rectangle(box(56, 806, 268, 884), 34 * S, fill=(248, 248, 250))
    d.rounded_rectangle(box(56, 806, 268, 884), 34 * S,
                        outline=(196, 212, 232), width=6 * S)
    d.ellipse(box(96, 646, 292, 806), fill=brown)              # head
    d.ellipse(box(92, 724, 226, 812), fill=cream)              # muzzle
    d.ellipse(box(104, 742, 158, 786), fill=(198, 44, 52))     # red nose
    d.ellipse(box(116, 750, 134, 766), fill=(255, 170, 160))
    d.arc(box(196, 688, 248, 724), 15, 165, fill=(52, 36, 28),
          width=8 * S)                                         # closed eye
    d.arc(box(150, 786, 206, 820), 20, 130, fill=(52, 36, 28),
          width=7 * S)                                         # sleepy smile
    d.ellipse(box(210, 736, 246, 762), fill=(226, 150, 130, 160))  # cheek
    d.polygon(sc([(262, 668), (322, 626), (330, 688), (282, 712)]),
              fill=dark)                                       # ear
    # antlers; a striped nightcap hangs off one
    for ax, ay, flip in [(150, 656, -1), (238, 640, 1)]:
        d.line(sc([(ax, ay), (ax + 34 * flip, ay - 96)]),
               fill=(214, 186, 148), width=13 * S)
        for t, ln in [(0.35, 44), (0.62, 38), (0.88, 30)]:
            bx, by = ax + 34 * flip * t, ay - 96 * t
            d.line(sc([(bx, by), (bx + ln * flip, by - 34)]),
                   fill=(214, 186, 148), width=10 * S)
    d.polygon(sc([(252, 548), (330, 470), (356, 560), (292, 600)]),
              fill=(66, 132, 176))                             # nightcap
    d.line(sc([(268, 578), (344, 540)]), fill=(248, 248, 250), width=16 * S)
    d.ellipse(box(318, 442, 358, 482), fill=(248, 248, 250))
    # harness half on: one strap buckled, the other hanging open
    d.arc(box(420, 712, 586, 918), 250, 118, fill=(178, 34, 44), width=18 * S)
    d.rectangle(box(548, 782, 584, 820), outline=(250, 204, 84), width=8 * S)
    d.line(sc([(560, 820), (606, 896)]), fill=(178, 34, 44), width=14 * S)
    d.ellipse(box(594, 884, 622, 912), fill=(250, 204, 84))    # dangling bell
    d.ellipse(box(500, 742, 530, 772), fill=(250, 204, 84))

    # --- dream bubbles: a carrot ---
    for cx, cy, r in [(330, 596, 16), (372, 548, 26), (440, 470, 74)]:
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r),
                  fill=(240, 246, 255, 235), outline=(170, 196, 228),
                  width=5 * S)
    d.polygon(sc([(404, 430), (452, 430), (428, 524)]), fill=(238, 122, 40))
    for dx in (-16, 0, 16):
        d.line(sc([(428 + dx, 428), (428 + dx * 2, 396)]),
               fill=(52, 150, 84), width=9 * S)
    d.line(sc([(414, 462), (442, 462)]), fill=(198, 92, 30), width=6 * S)
    d.line(sc([(420, 490), (438, 490)]), fill=(198, 92, 30), width=6 * S)

    # --- alarm clock ringing, ignored, half-buried in snow ---
    d.ellipse(box(560, 852, 646, 938), fill=(250, 248, 240),
              outline=(178, 34, 44), width=10 * S)
    d.line(sc([(603, 895), (603, 868)]), fill=(52, 44, 48), width=8 * S)
    d.line(sc([(603, 895), (626, 906)]), fill=(52, 44, 48), width=8 * S)
    d.ellipse(box(552, 832, 588, 862), fill=(212, 160, 52))
    d.ellipse(box(618, 832, 654, 862), fill=(212, 160, 52))
    for r in (58, 76):
        d.arc(box(603 - r, 895 - r, 603 + r, 895 + r), 200, 340,
              fill=(120, 140, 180), width=5 * S)
    d.ellipse(box(540, 916, 680, 950), fill=(240, 246, 252))

    # --- falling snow (last, so flakes drift over the whole scene) ---
    for _ in range(260):
        x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
        r = rng.uniform(2, 5)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 255, 255, 190))

    return img.resize((1024, 1024), Image.LANCZOS)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.png.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    draw_scene().save(target, "PNG", optimize=True)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
