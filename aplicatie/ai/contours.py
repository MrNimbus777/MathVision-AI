if __name__ != '__main__':
    import sys, os
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    import cv2
    import numpy as np
    
    class ContoursAgent:
        def __init__(self):
            pass
        
        def getContours(self, img):
            if len(img.shape) == 3 and img.shape[2] == 3:
                img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            else:
                img_gray = img.copy()

            _, thresh = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)
            contours, _ = cv2.findContours(
                thresh,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            valid_contours = [c for c in contours if cv2.contourArea(c) > 30]
            valid_contours = sorted(valid_contours, key=lambda c: cv2.boundingRect(c)[0])
            square_crops = []

            for cnt in valid_contours:
                x, y, w, h = cv2.boundingRect(cnt)
                size = max(w, h)

                square_img = np.zeros((size, size), dtype=np.uint8)

                crop = img_gray[y:y+h, x:x+w]

                x_offset = (size - w) // 2
                y_offset = (size - h) // 2

                square_img[y_offset:y_offset+h, x_offset:x_offset+w] = crop

                square_crops.append(square_img)

            return square_crops