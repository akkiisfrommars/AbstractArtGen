import argparse
import random
import os

from abstract_art_generator import AbstractArtGenerator, GenerationParameters, load_config, export_dataset

def main():
    parser = argparse.ArgumentParser(description='Generate abstract art datasets.')
    parser.add_argument('--config', type=str, default='config.json', help='Path to configuration file.')
    parser.add_argument('--output-dir', type=str, help='Override output directory.')
    parser.add_argument('--num-images', type=int, help='Override number of images to generate.')
    parser.add_argument('--seed', type=int, help='Set a specific seed for reproducibility.')

    args = parser.parse_args()

    config = load_config(args.config)

    if args.output_dir:
        config['output_dir'] = args.output_dir
    if args.num_images:
        config['num_images'] = args.num_images

    output_dir = config['output_dir']
    num_images = config['num_images']
    generation_params_dict = config['generation_params']

    # Handle None for num_shapes to use default
    if generation_params_dict.get('num_shapes') is None:
        generation_params_dict['num_shapes'] = random.randint(5, 20)

    params = GenerationParameters.from_dict(generation_params_dict)

    generator = AbstractArtGenerator(width=config['image_width'], height=config['image_height'])

    images = []
    filenames = []

    for i in range(num_images):
        current_seed = args.seed if args.seed is not None else random.randint(0, 1000000)
        img = generator.generate_art(current_seed, params.to_dict())
        filename = f'art_{current_seed}_{i}.png'
        images.append(img)
        filenames.append(filename)

        if args.seed is None: # If a specific seed is provided, don't increment it for next image
            pass # Seed is already set for all images if args.seed is not None

    export_dataset(images, filenames, output_dir)
    print(f'Generated {num_images} images in {output_dir}')

if __name__ == '__main__':
    main()
