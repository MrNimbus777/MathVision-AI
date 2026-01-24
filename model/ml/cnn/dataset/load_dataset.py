import numpy as np
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
paths =  [
    os.path.join(base_dir, 'x_full.npy'),
    os.path.join(base_dir, 'y_full.npy')
]

x_full = []
y_full = []

def loadDataset():
    global x_full, y_full
    x_full = np.load(paths[0], mmap_mode='r')
    y_full = np.load(paths[1], allow_pickle=True)
    return x_full, y_full

def getDataset():
    return x_full, y_full

def getClasses(return_ids=False):
    Y = np.load(paths[1], allow_pickle=True) if len(y_full) == 0 else y_full
    lables, count = np.unique(Y, return_counts=True)
    if return_ids:
        ids = [id for id, _ in enumerate(lables)]
        return [lables, count, ids] 
    return [lables, count]