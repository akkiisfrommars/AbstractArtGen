import os
from PIL import Image
from typing import List, Dict, Any

def export_dataset(images: List[Image.Image], filenames: List[str], output_dir: str):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for img, filename in zip(images, filenames):
        filepath = os.path.join(output_dir, filename)
        img.save(filepath)
        print(f'Saved image to {filepath}')
