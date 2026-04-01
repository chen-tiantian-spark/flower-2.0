import numpy as np
from PIL import Image, ImageFilter
import sys

def remove_background(input_path, output_path):
    img = Image.open(input_path).convert('RGB')
    arr = np.array(img).astype(np.float32) / 255.0
    
    # Estimate the background image using a very large max filter then median filter
    # This will "eat" the dark foreground (sprout & shadow) and fill it with the lighter background.
    # To do this safely on a 638x672 image, we can downscale, filter, and upscale.
    small_img = img.resize((img.width // 10, img.height // 10), Image.Resampling.BILINEAR)
    # Apply max filter to expand the bright background
    bg_small = small_img.filter(ImageFilter.MaxFilter(9))
    # Apply smoothing
    bg_small = bg_small.filter(ImageFilter.GaussianBlur(5))
    
    # Upscale back to original size
    bg_img = bg_small.resize(img.size, Image.Resampling.BICUBIC)
    bg_arr = np.array(bg_img).astype(np.float32) / 255.0
    
    # Prevent division by zero
    bg_arr[bg_arr < 0.01] = 0.01
    
    # Flat field correction: Image = Original / Background
    result = arr / bg_arr
    
    # The background should now be exactly 1.0. To be safe, we multiply by a slight factor
    # to ensure it hits 255 and doesn't hover at 254 due to compression artifacts.
    result = result * 1.02
    
    result = np.clip(result * 255.0, 0, 255).astype(np.uint8)
    
    out_img = Image.fromarray(result, 'RGB')
    out_img.save(output_path, 'PNG')
    print(f"Saved perfectly flattened image to {output_path}")

if __name__ == '__main__':
    remove_background('welcome-icon.png', 'welcome-icon-nobg.png')
