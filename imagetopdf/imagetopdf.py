from PIL import Image
images = ["image1.jpg", "image2.jpg", "image3.jpg", "image4.jpg", "image5.jpg", "image6.jpg", "image7.jpg", "image8.jpg"] # List of image file paths
image_list = []
for file in images:
    img = Image.open(file).convert ("RGB") # Open each image and convert to RGB
    image_list.append(img) # Append the image to the list

image_list[0].save(
    "output.pdf",
    Save_all=True,
    append_images=image_list[1:],
) # Save the first image as a PDF and append the rest of the images to it

print("PDF created successfully!")