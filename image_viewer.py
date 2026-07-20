import cv2

def reading_image(filename):

    image = cv2.imread(filename)
    return image

def displaying_image(image):
    
    cv2.imshow("Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
