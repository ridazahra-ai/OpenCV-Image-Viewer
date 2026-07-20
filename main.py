import image_viewer

def main():

    filename = r"images\image.jpg"
    reading_image = image_viewer.reading_image(filename)
    
    if reading_image is None:
        print("Failed to read an image.")
        
    else:

        displaying_image = image_viewer.displaying_image(reading_image)

        return displaying_image
    
if __name__ == "__main__":
    main()
