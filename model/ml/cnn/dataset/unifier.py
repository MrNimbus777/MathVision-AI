if __name__ == '__main__':
    from mnist import MnistDataloader
    from handwritten_syms import load_symbols
    from augmentation import *
    
    import numpy as np
    from os.path import join
    from os import scandir
    import json
    import cv2

    mnist_loader = MnistDataloader()
    (mnist_x_train, mnist_y_train), (mnist_x_test, mnist_y_test) = mnist_loader.load_data()

    X_0 = np.concatenate([mnist_x_train, mnist_x_test])
    Y_0 = np.concatenate([mnist_y_train, mnist_y_test])

    syms_path = join(__file__, '../handwritten_syms/extracted_images')
    syms = [
        '+',
        '(',
        ')',
        'slash',
        'mul_x',
        'mul_dot'
    ]

    for sym in syms:
        print(f"Loading symbol: {sym}")
        sym_x, sym_y = load_symbols(join(syms_path, sym), sym)
        X_0 = np.concatenate([X_0, sym_x])
        Y_0 = np.concatenate([Y_0, sym_y])
    generated_path = join(__file__, '../generated')
    
    X_gen = []
    Y_gen = []

    for entry in scandir(generated_path):
        if entry.is_file():
            img = cv2.imread(entry.path, cv2.IMREAD_GRAYSCALE)
            if img is not None:
                X_gen.append(img)
                Y_gen.append(str(entry.name.split('!-!')[0]))
    
    X_0 = np.concatenate([X_0, X_gen])
    Y_0 = np.concatenate([Y_0, Y_gen])
    
    labels, counts = np.unique(Y_0, return_counts=True)
    print(f'Total classes: {len(labels)}')
    sorted_class_dict = dict(sorted(zip(labels, counts), key=lambda item: item[1], reverse=True))
    
    goal = int(sorted_class_dict[next(iter(sorted_class_dict))])
    
    print(f'Each class goal: {goal}')
    
    x_full = []
    y_full = []
    
    for cls in labels:
        cls_indices = np.where(Y_0 == cls)[0]
        cls_images = [X_0[i] for i in cls_indices]
        
        current_count = len(cls_images)
        times_to_add = max(0, goal - current_count)
        
        print(f'{cls}: {times_to_add} more images.')

        x_full.extend([augment(img) for img in cls_images])
        y_full.extend([cls]*current_count)

        for i in range(times_to_add):
            img_to_duplicate = cls_images[i % current_count]
            new_img = augment(img_to_duplicate)
            x_full.append(new_img)
            y_full.append(cls)
    
    output_x_path = join(__file__, '../x_full.npy')
    output_y_path = join(__file__, '../y_full.npy')
    
    print(f'Final datase size: {len(y_full)} samples')
    
    np.save(output_x_path, x_full)
    np.save(output_y_path, y_full)
    
    Y_map = {str(label): int(idx) for idx, label in enumerate(np.unique(y_full))}
    with open(join(__file__, "../../../classes.json"), "w") as f:
        json.dump(Y_map, f, indent=2)
    
    print("\n=== Class Mapping ===")
    print("Classes map (for model training):")
    for (x, y) in sorted(Y_map.items(), key=lambda item: item[1]): 
        print(f'  {y}: {x}')