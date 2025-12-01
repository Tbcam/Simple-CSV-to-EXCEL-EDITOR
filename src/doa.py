import csv
from pathlib import Path
from datetime import datetime

def convert_all_csv_in_current_folder():
    folder = Path.cwd()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    for csv_path in folder.glob("*.csv"):
        if "_export_" in csv_path.stem:
            continue

        output_name = f"{csv_path.stem}_export_{timestamp}.csv"
        output_path = folder / output_name

        with csv_path.open("r", encoding="utf-8", newline="") as fin, \
             output_path.open("w", encoding="utf-8", newline="") as fout:

            reader = csv.reader(fin, delimiter=",")
            writer = csv.writer(fout, delimiter=";")

            for row in reader:
                new_row = [cell.replace(".", ",") for cell in row]
                writer.writerow(new_row)

        print(f"Converted: {csv_path.name} -> {output_name}")

if __name__ == "__main__":
    convert_all_csv_in_current_folder()