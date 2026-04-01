from PIL import Image

# For the App Icon
img = Image.open('icon.png').convert("RGBA")
img_192 = img.resize((192, 192), Image.LANCZOS)
img_192.save('icon-192.png')
img_512 = img.resize((512, 512), Image.LANCZOS)
img_512.save('icon-512.png')

# For the Welcome Icon (remove background or keep and use mix-blend-mode)
# Let's actually remove the white background to be safe.
welcome_img = Image.open('welcome-icon.png').convert("RGBA")
datas = welcome_img.getdata()

new_data = []
for item in datas:
    # If it is very close to white, make it transparent
    # The image has shadows, so we should convert white to alpha based on brightness
    r, g, b, a = item
    if r > 240 and g > 240 and b > 240:
        # A simple linear gradient to transparency
        # To avoid harsh edges, but maybe it's too complex.
        pass
    new_data.append(item)

# Actually, I won't do background removal here, I'll use CSS mix-blend-mode: multiply! It's much cleaner for soft shadows.
