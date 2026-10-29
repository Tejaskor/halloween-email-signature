import glob, os, subprocess, sys
from PIL import Image

# tiles in stage (1x) coordinates; frames are rendered at 1.5x
TILES = {"left": (0, 0, 240, 250), "top": (240, 0, 700, 30), "right": (650, 30, 700, 220), "bottom": (240, 220, 700, 250)}
S = 1.5
GIFSICLE = "node_modules/gifsicle/vendor/gifsicle"
out_dir = sys.argv[1]
frames = [Image.open(f).convert("RGB") for f in sorted(glob.glob("sframes/f*.png"))]
for name, (x0, y0, x1, y1) in TILES.items():
    tile = [f.crop((int(S * x0), int(S * y0), int(S * x1), int(S * y1))) for f in frames]
    # one shared palette per tile keeps colours stable across frames
    pal = Image.new("RGB", (tile[0].width, tile[0].height * 3))
    for j, k in enumerate((0, len(tile) // 3, 2 * len(tile) // 3)):
        pal.paste(tile[k], (0, j * tile[0].height))
    pal = pal.quantize(colors=128, method=Image.MEDIANCUT)
    q = [t.quantize(palette=pal, dither=Image.Dither.NONE) for t in tile]
    # snap the background entry to pure white
    p = q[0].getpalette()
    bg = q[0].getpixel((0, 0))
    p[3 * bg:3 * bg + 3] = [255, 255, 255]
    for im in q:
        im.putpalette(p)
    raw = f"raw-{name}.gif"
    q[0].save(raw, save_all=True, append_images=q[1:], duration=125, loop=0, disposal=1)
    dst = os.path.join(out_dir, f"halloween-{name}.gif")
    subprocess.run([GIFSICLE, "-O3", "--lossy=30", raw, "-o", dst], check=True)
    print(name, os.path.getsize(dst))
