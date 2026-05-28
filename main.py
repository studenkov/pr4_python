import os
import time
from multiprocessing import Pool
from PIL import Image

INPUT_FOLDER = "input_images"
OUTPUT_FOLDER = "processed"

def create_test_images(directory, count=20):
    os.makedirs(directory, exist_ok=True)
    for i in range(count):
        img = Image.new("RGB", (1200, 1600), color=(i * 10, 50, 100))
        img.save(os.path.join(directory, f"img_{i}.jpg"))


def process_image(filename):
    img = Image.open(os.path.join(INPUT_FOLDER, filename))

    img = img.transpose(Image.ROTATE_270)
    img = img.resize((800, 600), Image.LANCZOS)
    img = img.convert("L")

    img.save(os.path.join(OUTPUT_FOLDER, f"out_{filename}"))


if __name__ == "__main__":
    create_test_images(INPUT_FOLDER, count=20)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(".jpg")]

    start_time = time.time()
    for file in files:
        process_image(file)
    sequential_time = time.time() - start_time

    for file in os.listdir(OUTPUT_FOLDER):
        os.remove(os.path.join(OUTPUT_FOLDER, file))

    start_time = time.time()
    with Pool() as pool:
        pool.map(process_image, files)
    parallel_time = time.time() - start_time

    print(f"Последовательная обработка: {sequential_time:.4f} сек")
    print(f"Параллельная обработка: {parallel_time:.4f} сек")
