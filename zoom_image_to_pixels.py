import cv2
import cvzoomwindow


FILENAME = 'iphone_as_upper_camera_position_all_objects.JPG'
def main() -> None:
    input_frame = cv2.imread(FILENAME)
    zw = cvzoomwindow.CvZoomWindow("Zoomable to pixels input frame")
    zw.imshow(input_frame)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
