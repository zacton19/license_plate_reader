from skimage import measure
from skimage.measure import regionprops
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import car_locator

# creates new numpy array of pixels grouped into labels
labelled_image=measure.label(car_locator.black_and_white_car)

# max width and height relative to whole image
plate_dimensions = (0.03*labelled_image.shape[0], 0.3*labelled_image.shape[0], 0.05*labelled_image.shape[1], 0.4*labelled_image.shape[1])
min_height, max_height, min_width, max_width = plate_dimensions
plate_objects_cordinates = []
plate_like_objects = []

# creates window and shows gray image
fig, ax1 = plt.subplots(1)
ax1.imshow(car_locator.gray_car_image, cmap="gray")

for region in regionprops(labelled_image):

    # area too small to be license plate
    if region.area < 50:
        continue

    # bounding box coords
    min_row, min_col, max_row, max_col = region.bbox
    region_height = max_row-min_row
    region_width = max_col-min_col

    # region must satisfy all conditionals of being a license plate
    if region_height >= min_height and region_height <= max_height and region_width >= min_width and region_width <= max_width and region_width > region_height:
        # cuts and saves one labelled box
        plate_like_objects.append(car_locator.black_and_white_car[min_row:max_row,
                                  min_col:max_col])

        # saved coords of that sync up index wise with the image cutout
        plate_objects_cordinates.append((min_row, min_col,
                                              max_row, max_col))


        rectBorder = patches.Rectangle((min_col, min_row), max_col-min_col, max_row-min_row, edgecolor="red", linewidth=2, fill=False)
        ax1.add_patch(rectBorder)

plt.show()

        
