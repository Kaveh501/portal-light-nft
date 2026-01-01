from PIL import Image, ImageDraw
import math
import random

# -------------------
# SETTINGS
# -------------------
W, H = 512, 512
CENTER_X = W // 2
FRAMES = 48
frames = []


def safe_ellipse(draw, x0, y0, x1, y1, fill):
    if x1 < x0:
        x0, x1 = x1, x0
    if y1 < y0:
        y0, y1 = y1, y0
    draw.ellipse((x0, y0, x1, y1), fill=fill)


for t in range(FRAMES):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)

    phase = (2 * math.pi / FRAMES) * t

    # ===================
    # PORTAL LIGHT BEAM
    # ===================
    beam_width = 80 + int(math.sin(phase * 2) * 15)
    beam_alpha = 120 + int(math.sin(phase * 3) * 40)

    for y in range(0, H, 8):
        glow = int(40 * math.sin((y / H) * math.pi))
        x_offset = int(math.sin(phase * 4 + y * 0.05) * 6)

        color = (80, 180, 255, beam_alpha - glow)
        draw.rectangle(
            (
                CENTER_X - beam_width // 2 + x_offset,
                y,
                CENTER_X + beam_width // 2 + x_offset,
                y + 8
            ),
            fill=color
        )

    # ===================
    # ENERGY RINGS (portal core)
    # ===================
    for i in range(6):
        r = 40 + i * 10 + int(math.sin(phase * 3 + i) * 6)
        alpha = 200 - i * 25
        safe_ellipse(
            draw,
            CENTER_X - r,
            120 - r,
            CENTER_X + r,
            120 + r,
            (120, 220, 255, alpha)
        )

    # ===================
    # PARTICLES (energy dust)
    # ===================
    random.seed(t)
    for _ in range(25):
        px = CENTER_X + random.randint(-beam_width//2, beam_width//2)
        py = random.randint(120, H)
        size = random.randint(2, 4)
        safe_ellipse(
            draw,
            px - size,
            py - size,
            px + size,
            py + size,
            (180, 240, 255, 180)
        )

    # ===================
    # GROUND GLOW
    # ===================
    ground_pulse = int(math.sin(phase * 2) * 20)
    safe_ellipse(
        draw,
        CENTER_X - 140 - ground_pulse,
        H - 80,
        CENTER_X + 140 + ground_pulse,
        H - 20,
        (80, 180, 255, 180)
    )

    frames.append(img)

# -------------------
# EXPORT GIF
# -------------------
frames[0].save(
    "portal_light_ufo_arrival.gif",
    save_all=True,
    append_images=frames[1:],
    duration=60,
    loop=0,
    disposal=2
)
