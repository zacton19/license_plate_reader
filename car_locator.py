from skimage.io import imread
from skimage.filters import threshold_otsu
import matplotlib.pyplot as plt



car_image = imread("test_images/images.jpg", as_gray=True)

print(car_image.shape)


# rather than being 0-1, it is now 0 to 255
gray_car_image = car_image * 255

#creates window with 2 image slots
#fig, (ax1,ax2) = plt.subplots(1,2)
#shows gray_car_image in first slot
#ax1.imshow(gray_car_image, cmap="gray")

#creates cutoff for white or black
black_and_white_car_image_threshold = threshold_otsu(gray_car_image)

# creates new numpy array with true and false for black and white
black_and_white_car = gray_car_image > black_and_white_car_image_threshold

#ax2.imshow(black_and_white_car, cmap="gray")

#plt.show()


