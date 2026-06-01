# Project: Grayscale Image Manipulator

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# Load image
img = mpimg.imread(r"C:\Users\panka\OneDrive\Desktop\Data science\project 2\sample.png")

# Shape of image
print("Image Shape:", img.shape)

# Convert to grayscale
gray = np.mean(img[:, :, :3], axis=2)

# Increase brightness
bright = np.clip(img + 50, 0, 255)

# Decrease brightness
dark = np.clip(img - 50, 0, 255)

# Horizontal flip
flip_horizontal = np.fliplr(img)

# Vertical flip
flip_vertical = np.flipud(img)

# Crop a region
crop = img[100:300, 100:300]

# Display images
fig, axes = plt.subplots(2, 4, figsize=(18, 8))

axes[0,0].imshow(img)
axes[0,0].set_title("Original")

axes[0,1].imshow(gray, cmap='gray')
axes[0,1].set_title("Grayscale")

axes[0,2].imshow(bright.astype(np.uint8))
axes[0,2].set_title("Bright")

axes[0,3].imshow(dark.astype(np.uint8))
axes[0,3].set_title("Dark")

axes[1,0].imshow(flip_horizontal)
axes[1,0].set_title("Horizontal Flip")

axes[1,1].imshow(flip_vertical)
axes[1,1].set_title("Vertical Flip")

axes[1,2].imshow(crop)
axes[1,2].set_title("Cropped")

# Hide empty subplot
axes[1,3].axis('off')

# Remove axes
for ax in axes.flat:
    ax.axis("off")

plt.tight_layout()
plt.show()