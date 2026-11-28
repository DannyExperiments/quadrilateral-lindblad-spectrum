"""Render a rotating 3D view of the free spectral curves at G=1."""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--font', required=True, help='Path to a TrueType sans-serif font')
parser.add_argument('--output', type=Path, default=Path(__file__).with_name('guide.gif'))
args = parser.parse_args()
title = ImageFont.truetype(args.font, 35)
body = ImageFont.truetype(args.font, 19)
small = ImageFont.truetype(args.font, 17)
frames = []
q_values = [math.pi * i / 12 for i in range(-12, 13)]
for index in range(60):
    yaw = 0.5 + 0.32 * math.sin(2 * math.pi * index / 60)
    pitch = 0.46 + 0.11 * math.sin(2 * math.pi * index / 60 + 0.5)
    image = Image.new('RGB', (860, 560), '#f5f6f1')
    draw = ImageDraw.Draw(image, 'RGBA')
    draw.text((40, 24), 'How the free curves fill the spectrum', fill='#152c32', font=title)
    draw.text((42, 72), 'G = 1  •  momentum q lifts each curve above its complex-plane image',
              fill='#375b60', font=body)

    def project(x, y, h):
        sideways = x * math.cos(yaw) - y * math.sin(yaw)
        depth = x * math.sin(yaw) + y * math.cos(yaw)
        return (430 + 59 * sideways, 382 + 59 * (depth * math.sin(pitch) - h * math.cos(pitch)))

    corners = [(-4, 0), (0, 4), (4, 0), (0, -4)]
    footprint = [project(x, y, 0) for x, y in corners]
    draw.polygon(footprint, fill=(89, 184, 165, 48))
    draw.line(footprint + footprint[:1], fill='#247d75', width=3)
    draw.line([(120, 125), (120, 320)], fill='#547277', width=2)
    draw.text((115, 101), 'q', font=small, fill='#375b60')
    for py, label in [(142, '+π'), (222, '0'), (302, '−π')]:
        draw.line([(115, py), (125, py)], fill='#547277', width=2)
        draw.text((79, py-10), label, font=small, fill='#375b60')

    for q in q_values:
        h = 0.45 + 2.9 * (q + math.pi) / (2 * math.pi)
        outline = []
        for j in range(101):
            angle = 2 * math.pi * j / 100
            x = 4 * math.cos(q/2) * math.cos(angle)
            y = 4 * math.sin(q/2) * math.sin(angle)
            outline.append(project(x, y, h))
        if abs(abs(q) - math.pi) < 1e-9 or abs(q) < 1e-9:
            draw.line(outline, fill='#253f7e', width=3)
        else:
            draw.line(outline, fill=(49, 88, 161, 117), width=2)

    for (x, y), label in zip(corners, ['−8', '+4i', '0', '−4i']):
        px, py = project(x, y, 0)
        draw.ellipse((px-4, py-4, px+4, py+4), fill='#247d75')
        dx = -40 if x < 0 or y > 0 else 10
        left, top = px + dx, py + 5
        width = draw.textlength(label, font=small)
        draw.rounded_rectangle((left-3, top-1, left+width+3, top+20), radius=3,
                               fill=(245, 246, 241, 236))
        draw.text((left, top), label, fill='#184e50', font=small)

    draw.line((42, 506, 818, 506), fill='#abc7c2', width=1)
    draw.text((42, 521), 'Blue  free symbol slices', fill='#253f7e', font=small)
    draw.text((316, 521), 'Teal  their filled projection D', fill='#176c65', font=small)
    frames.append(image)
frames[0].save(args.output, save_all=True, append_images=frames[1:], duration=62, loop=0, optimize=True)
