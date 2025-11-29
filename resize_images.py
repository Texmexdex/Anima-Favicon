import os
import glob
from PIL import Image
from tqdm import tqdm

def resize_images(source_folder='output', destination_folder='output_resized_48x48', target_size=(48, 48)):
    """
    Finds all .png images in the source folder, resizes them to 32x32,
    and saves them to the destination folder.
    """

    # Ensure the destination directory exists
    os.makedirs(destination_folder, exist_ok=True)

    # Find all .png files in the source folder
    image_paths = glob.glob(os.path.join(source_folder, '*.png'))

    if not image_paths:
        print(f"No .png images found in the '{source_folder}' directory.")
        print("Please ensure you have run 'run.bat' first to generate images.")
        return

    print(f"Found {len(image_paths)} images to resize to {target_size[0]}x{target_size[1]} pixels.")

    # Process each image with a progress bar
    for image_path in tqdm(image_paths, desc="Resizing Images"):
        try:
            # Construct destination path
            file_name = os.path.basename(image_path)
            destination_path = os.path.join(destination_folder, file_name)

            # Open, resize, and save the image
            with Image.open(image_path) as img:
                # Using LANCZOS filter for high-quality downscaling
                img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
                img_resized.save(destination_path, 'PNG')

        except Exception as e:
            print(f"\nCould not process {image_path}. Error: {e}")

if __name__ == "__main__":
    resize_images()
