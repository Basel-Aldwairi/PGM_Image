import numpy as np
from PIL import Image

def pgm_to_np(pgm_file):
    lines = []

    with open(pgm_file, 'r') as f:
        lines = f.readlines()

    valid_lines = [line for line in lines if line[0] != '#']

    width, height = (int(s) for s in valid_lines[1].split())

    max_val = int(valid_lines[2])

    img_mat = []
    np_img = np.zeros((height, width))
    for i in range(3, height + 3):
        array = [int(num) for num in valid_lines[i].split()]
        np_arr = np.array(array)
        # print(np_arr)
        np_img[i - 3, :] = np_arr

    np_img = np_img.astype(np.uint8)

    return np_img


def to_pgm(file_path, output_file):
    img = Image.open(file_path)
    img_np = np.array(img)[:, :, 0]

    img_format = 'P2'
    height, width = img_np.shape
    max_val = 255

    lines = []
    lines.append(img_format)
    lines.append(f'{width} {height}')
    lines.append(str(max_val))

    # img_lines = []
    for i in range(height):
        img_array = img_np[i, :]
        img_str = str(img_array)[1:-1].replace('\n', '')
        lines.append(img_str)

    with open(output_file, 'w') as f:

        for line in lines:
            f.write(line)
            f.write('\n')