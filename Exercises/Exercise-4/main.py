import glob
import json
import csv
import pandas as pd

def main():
    # your code here
    data_dir = "data"
    file_no = 0
    for file in glob.glob(f"{data_dir}/**/*.json", recursive=True):
        print(f"file: {file}")

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

            df = pd.json_normalize(
                data
            )

            if file_no == 0:
                main_df = df
            else:
                main_df = pd.concat([main_df, df], ignore_index=True)

        file_no += 1
        output_csv = "test.csv"
        main_df.to_csv(
            output_csv,
            mode="w",
            encoding="utf-8"
        )

if __name__ == "__main__":
    main()
