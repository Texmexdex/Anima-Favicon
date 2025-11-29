import os
import glob
from tqdm import tqdm
from rembg import remove

def process_images(input_folder='input', output_folder='output'):
    """
    Finds all .png images in the input folder, removes their backgrounds,
    and saves them to the output folder.
    """
    
    # Ensure the output directory exists
    os.makedirs(output_folder, exist_ok=True)
    
    # Find all .png files in the input folder
    image_paths = glob.glob(os.path.join(input_folder, '*.png'))
    
    if not image_paths:
        print(f"No .png images found in the '{input_folder}' directory. Please add images and try again.")
        return

    print(f"Found {len(image_paths)} images to process.")

    # Process each image with a progress bar
    for image_path in tqdm(image_paths, desc="Processing Images"):
        try:
            # Construct input and output paths
            file_name = os.path.basename(image_path)
            output_path = os.path.join(output_folder, file_name)

            # Read the input image file
            with open(image_path, 'rb') as f_in:
                input_data = f_in.read()

            # Remove the background
            output_data = remove(input_data)

            # Write the output image file
            with open(output_path, 'wb') as f_out:
                f_out.write(output_data)
        
        except Exception as e:
            print(f"\nCould not process {image_path}. Error: {e}")

if __name__ == "__main__":
    process_images()