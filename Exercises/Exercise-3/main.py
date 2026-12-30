import boto3
import requests
import io, gzip, requests
from botocore.exceptions import ClientError

def main():
    # your code here
    s3 = boto3.client("s3")

    key = "crawl-data/CC-MAIN-2022-05/wet.paths.gz"   # use the key from your exercise
    url = f"https://data.commoncrawl.org/{key}"

    try:
        r = requests.get(url, timeout=60)
        r.raise_for_status()

        with gzip.GzipFile(fileobj=io.BytesIO(r.content)) as f:
            lines = f.read().decode("utf-8").splitlines()
            line_to_remember = lines[0]

        key = line_to_remember
        url = f"https://data.commoncrawl.org/{key}"

        r = requests.get(url, timeout=60)
        r.raise_for_status()

        with gzip.GzipFile(fileobj=io.BytesIO(r.content)) as f:
            i = 0
            for line in f:
                printline = line.decode("utf-8").strip()
                print(printline)

                i += 1

                if i > 100:
                    break
        print("Download complete.")
    except ClientError as e:
        print(f"Download failed: {e}")


if __name__ == "__main__":
    main()
