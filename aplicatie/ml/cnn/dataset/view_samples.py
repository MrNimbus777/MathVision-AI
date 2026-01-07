if __name__ == '__main__':
    import matplotlib.pyplot as plt
    import numpy.random as R

    from load_dataset import *

    x, y = loadDataset()

    len = len(x)

    cols = 30
    n_samples = 120

    classes = getClasses()
    print(classes)

    plt.figure(figsize=(12, 3))

    for i in range(n_samples):
        j = R.randint(len)
        plt.subplot(n_samples//cols+1, cols, i+1)
        plt.imshow(x[j], cmap="gray")
        plt.title(f"{y[j]}")
        plt.axis("off")

    plt.show()