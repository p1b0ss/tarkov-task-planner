"""Draw the app icon: neon route on a dark map tile."""
from pathlib import Path

from PIL import Image, ImageDraw


def render(size: int) -> Image.Image:
    scale = 8
    canvas = size * scale
    image = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    radius = canvas // 5
    draw.rounded_rectangle((0, 0, canvas - 1, canvas - 1), radius=radius, fill=(18, 22, 28, 255))

    def point(x: float, y: float) -> tuple[int, int]:
        return int(x * canvas), int(y * canvas)

    route = [point(0.16, 0.74), point(0.36, 0.52), point(0.33, 0.30), point(0.56, 0.22),
             point(0.78, 0.40), point(0.66, 0.68), point(0.84, 0.82)]
    width = int(canvas * 0.095)
    border = width + max(2, int(canvas * 0.035))
    draw.line(route, fill=(0, 0, 0, 255), width=border, joint="curve")
    draw.line(route, fill=(57, 255, 20, 255), width=width, joint="curve")
    for x, y in route:
        outer = int(canvas * 0.085)
        inner = int(canvas * 0.05)
        draw.ellipse((x - outer, y - outer, x + outer, y + outer), fill=(0, 0, 0, 255))
        draw.ellipse((x - inner, y - inner, x + inner, y + inner), fill=(57, 255, 20, 255))
    return image.resize((size, size), Image.LANCZOS)


def main() -> None:
    target = Path(__file__).resolve().parent / "tarkov.ico"
    sizes = [256, 128, 64, 48, 32, 16]
    render(256).save(target, format="ICO", sizes=[(size, size) for size in sizes])
    print(target)


if __name__ == "__main__":
    main()
