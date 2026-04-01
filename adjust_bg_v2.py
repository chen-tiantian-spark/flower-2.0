from PIL import Image
import numpy as np

def process_image(input_path, output_path):
    img = Image.open(input_path).convert('RGB')
    arr = np.array(img).astype(np.float32)
    
    # We set the white point slightly below the minimum border value 
    # to ensure the entire background gradient is clipped to pure white.
    # Border mins were [228, 230, 235], so we use 225 for all channels to be safe.
    white_point = 224.0
    
    # Linear scale from 0..white_point to 0..255
    arr = arr * (255.0 / white_point)
    arr = np.clip(arr, 0, 255)
    
    img_out = Image.fromarray(arr.astype(np.uint8), 'RGB')
    img_out.save(output_path, "PNG")
    print(f"Saved {output_path} with white point {white_point}")

process_image('welcome-icon.png', 'welcome-icon-nobg.png')
