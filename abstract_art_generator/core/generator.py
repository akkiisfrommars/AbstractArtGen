from PIL import Image, ImageDraw
import random
from typing import Tuple, List, Dict, Any

class AbstractArtGenerator:
    def __init__(self, width: int = 512, height: int = 512):
        self.width = width
        self.height = height

    def generate_art(self, seed: int, params: Dict[str, Any]) -> Image.Image:
        random.seed(seed)
        image = Image.new('RGB', (self.width, self.height), self._get_random_color())
        draw = ImageDraw.Draw(image)
        self._draw_shapes(draw, params)
        return image

    def _get_random_color(self) -> Tuple[int, int, int]:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def _draw_shapes(self, draw: ImageDraw.ImageDraw, params: Dict[str, Any]):
        num_shapes = params.get('num_shapes', random.randint(5, 20))
        shape_types = params.get('shape_types', ['rectangle', 'ellipse', 'line'])
        max_size = params.get('max_size', min(self.width, self.height) // 4)
        line_width = params.get('line_width', 1)

        for _ in range(num_shapes):
            shape_type = random.choice(shape_types)
            color = self._get_random_color()
            x0 = random.randint(0, self.width)
            y0 = random.randint(0, self.height)
            x1 = random.randint(max(0, x0 - max_size), min(self.width, x0 + max_size))
            y1 = random.randint(max(0, y0 - max_size), min(self.height, y0 + max_size))

            if shape_type == 'rectangle':
                draw.rectangle([x0, y0, x1, y1], fill=color, outline=self._get_random_color())
            elif shape_type == 'ellipse':
                draw.ellipse([x0, y0, x1, y1], fill=color, outline=self._get_random_color())
            elif shape_type == 'line':
                draw.line([x0, y0, x1, y1], fill=color, width=line_width)
