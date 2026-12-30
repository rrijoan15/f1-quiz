from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter


DRIVERS = (
    "albon", "alonso", "arvid", "bearman", "bottas", "camara", "franco",
    "gabi", "gasly", "hadjar", "kimi", "leclerc", "lewis", "liam", "max",
    "nico", "norris", "oscar", "perez", "russell", "sainz", "stroll",
)
ROOT = Path(__file__).resolve().parent


def is_blue_background(pixel):
    red, green, blue = pixel[:3]
    return blue > 65 and blue > red * 1.22 and blue > green * 1.12


def cut_out(source):
    rgba = source.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size
    visited = bytearray(width * height)
    queue = deque()

    def add(x, y):
        index = y * width + x
        if not visited[index] and is_blue_background(pixels[x, y]):
            visited[index] = 1
            queue.append((x, y))

    for x in range(width):
        add(x, 0)
        add(x, height - 1)
    for y in range(height):
        add(0, y)
        add(width - 1, y)

    while queue:
        x, y = queue.popleft()
        if x:
            add(x - 1, y)
        if x + 1 < width:
            add(x + 1, y)
        if y:
            add(x, y - 1)
        if y + 1 < height:
            add(x, y + 1)

    mask = Image.new("L", (width, height), 255)
    mask_pixels = mask.load()
    for y in range(height):
        row_start = y * width
        for x in range(width):
            if visited[row_start + x]:
                mask_pixels[x, y] = 0
    mask = mask.filter(ImageFilter.GaussianBlur(radius=1.2))
    rgba.putalpha(mask)
    return rgba


def main():
    missing = [name for name in DRIVERS if not (ROOT / f"{name}.png").is_file()]
    if missing:
        raise FileNotFoundError("Missing driver picture(s): " + ", ".join(missing))

    for name in DRIVERS:
        input_path = ROOT / f"{name}.png"
        output_path = ROOT / f"{name}-cutout.png"
        with Image.open(input_path) as image:
            cut_out(image).save(output_path, optimize=True)
        print(f"Created {output_path.name}")


if __name__ == "__main__":
    main()
