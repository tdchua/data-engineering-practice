import sys
import requests
import pandas as pd


def main():
    # your code here
    url="https://www.ncei.noaa.gov/data/local-climatological-data/access/2021"
    try:
        html = requests.get(url).content
    except Exception as e:
        print("Error accessing website...")
        print(e)
        sys.exit(1)

    df_list = pd.read_html(html)
    df = df_list[-1]
    
    sorted_df = df.sort_values(by=["Last modified", "Name"], ascending=[False, True])
    # print(f"Sorted df:")
    # print(sorted_df)

    # print(f"Filename:")
    filename = sorted_df.iloc[0][0]
    last_modified = sorted_df.iloc[0][1]
    # print(filename)

    try:
        downloaded_url = f"{url}/{filename}"
        print(f"Downloading csv from {downloaded_url}, last modified: {last_modified}")
        response = requests.get(downloaded_url)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")
        if "text/html" in content_type.lower():
            raise ValueError(f"Expected a zipfile, got {content_type}")

        downloaded_filename = "downloaded_file.csv"
        with open(downloaded_filename, mode="wb") as file:
            print(f"Written csv file to downloaded_file.csv")
            file.write(response.content)

        pd_df = pd.read_csv(downloaded_filename)
        # print(f"Downloaded pd df")
        # print(pd_df)

        sorted_pd_df = pd_df.sort_values(by=["HourlyDryBulbTemperature"], ascending=[False]).head(1)
        highest_val = sorted_pd_df["HourlyDryBulbTemperature"].iloc[0]
        # print(f"Sorted downloaded df:")
        # print(sorted_pd_df[["STATION", "DATE", "LATITUDE", "LONGITUDE", "ELEVATION", "NAME", "HourlyDryBulbTemperature"]])
        # print(f"highest_val: {highest_val}")
        print(f"Filtered df on highest_val:")
        print(sorted_pd_df[sorted_pd_df["HourlyDryBulbTemperature"] == highest_val])

    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()
