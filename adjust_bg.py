from PIL import Image

def process_image(input_path, output_path):
    img = Image.open(input_path).convert('RGB')
    pixels = img.load()
    width, height = img.size
    
    # R_min: 234, G_min: 237, B_min: 243
    r_div, g_div, b_div = 234, 237, 243
    
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            new_r = min(255, int(r * 255 / r_div))
            new_g = min(255, int(g * 255 / g_div))
            new_b = min(255, int(b * 255 / b_div))
            pixels[x, y] = (new_r, new_g, new_b)
            
    img.save(output_path, "PNG")
    print(f"Saved {output_path}")

process_image('welcome-icon.png', 'welcome-icon-nobg.png')
