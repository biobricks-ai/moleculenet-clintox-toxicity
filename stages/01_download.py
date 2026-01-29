import os
import requests
import shutil

url = "http://deepchem.io.s3-website-us-west-1.amazonaws.com/datasets/clintox.csv.gz"
output_dir = "download"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "clintox.csv.gz")

print(f"Downloading from {url} to {output_path}...")
response = requests.get(url, stream=True)
if response.status_code == 200:
    with open(output_path, 'wb') as f:
        response.raw.decode_content = True
        shutil.copyfileobj(response.raw, f)
    print("Download complete.")
else:
    raise Exception(f"Failed to download file. Status code: {response.status_code}")
