import requests
import zipfile
import aiohttp

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
]


def main():
    # your code here
    import os
    os.makedirs("./downloads", exist_ok=True)

    filenames = [i.split('/')[-1] for i in download_uris]
    print(f"filenames: {filenames}")

    for uri, fname in zip(download_uris, filenames):
        try:
            response = requests.get(uri)
            response.raise_for_status()

            content_type = response.headers.get("Content-Type", "")
            if "text/html" in content_type.lower():
                raise ValueError(f"Expected a zipfile, got {content_type}")

            with open(os.path.join("./downloads", fname), mode="wb") as file:
                print(f"Written zip file to ./downloads/{fname}")
                file.write(response.content)

            path_to_zip_file = f"./downloads/{fname}"
            with zipfile.ZipFile(path_to_zip_file, 'r') as zip_ref:
                zip_ref.extractall("./downloads")

            print(f"Deleting zipped file: {path_to_zip_file}")
            os.remove(path_to_zip_file)
        except Exception as e:
            print(e)



if __name__ == "__main__":
    main()
