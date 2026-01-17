from PIL import Image

def convert_image_to_pdf(image_path, output_pdf):
    """Converts an image to a PDF."""
    try:
        # Open the image file
        image = Image.open(image_path)

        # Convert the image to RGB mode (ensuring compatibility)
        image = image.convert("RGB")

        # Save the image as a PDF
        image.save(output_pdf, format="PDF")
        
        print(f"Converted {image_path} to {output_pdf} successfully.")
    except Exception as e:
        print(f"Error: {e}")

# Define input image and output PDF file
image_path = "your_image.jpg"
output_pdf = "output.pdf"

# Call the function
convert_image_to_pdf(image_path, output_pdf)