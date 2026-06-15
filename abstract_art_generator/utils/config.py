import json
from typing import Dict, Any

DEFAULT_CONFIG = {
    'output_dir': 'output_images',
    'image_width': 512,
    'image_height': 512,
    'num_images': 10,
    'generation_params': {
        'num_shapes': None, # Use default if None
        'shape_types': ['rectangle', 'ellipse', 'line'],
        'max_size': 128,
        'line_width': 1
    }
}

def load_config(config_path: str = 'config.json') -> Dict[str, Any]:
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        # Merge with defaults to ensure all keys are present
        merged_config = DEFAULT_CONFIG.copy()
        merged_config.update(config)
        return merged_config
    except FileNotFoundError:
        print(f'Config file not found at {config_path}. Using default configuration.')
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any], config_path: str = 'config.json'):
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=4)
