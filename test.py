import os

cache_file = r'..\datasets\coco128\labels\train2017.cache.npy'
if os.path.exists(cache_file):
    os.remove(cache_file)
    print(f"Deleted existing cache file: {cache_file}")
