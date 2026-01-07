if __name__ != '__main__':
    import cv2
    import numpy as np
    import numpy.random as R
    
    R.seed(43)
    
    def rotate_keep_size(image, angle):
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
        return cv2.warpAffine(
            image, M, (w, h),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(0, 0, 0)
        )
        
    def shift(image, max_frac=0.1):
        h, w = image.shape[:2]
        dx = int(np.random.uniform(-max_frac, max_frac) * w)
        dy = int(np.random.uniform(-max_frac, max_frac) * h)

        M = np.float32([[1, 0, dx], [0, 1, dy]])
        return cv2.warpAffine(
            image, M, (w, h),
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(0, 0, 0)
        )
        
    def zoom(image, scale):
        h, w = image.shape[:2]
        center = (w // 2, h // 2)

        M = cv2.getRotationMatrix2D(center, 0, scale)
        return cv2.warpAffine(
            image, M, (w, h),
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(0, 0, 0)
        )
        
    def brightness(image, min_factor=0.8, max_factor=1.2):
        factor = R.uniform(min_factor, max_factor)
        image = image.astype(np.float32) * factor
        return np.clip(image, 0, 255).astype(np.uint8)
    
    def add_noise(image, sigma=10):
        noise = R.normal(0, sigma, image.shape).astype(np.float32)
        noisy = image.astype(np.float32) + noise
        return np.clip(noisy, 0, 255).astype(np.uint8)
    
    def augment(img):
        if R.rand() < 0.8:
            img = rotate_keep_size(img, R.uniform(-35, 35))

        if R.rand() < 0.8:
            img = shift(img, 0.1)

        if R.rand() < 0.8:
            img = zoom(img, R.uniform(0.9, 1.2))

        if R.rand() < 0.8:
            img = brightness(img, 0.8, 1.2)

        if R.rand() < 0.8:
            img = add_noise(img, 20)

        return img