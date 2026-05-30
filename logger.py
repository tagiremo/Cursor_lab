import csv
import os


class DataLogger:
    def __init__(self, filename="data.csv"):
        self.filename = filename

        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "timestamp",
                    "event_type",
                    "x",
                    "y",
                    "dx",
                    "dy",
                    "speed",
                    "acceleration",
                    "distance_from_prev"
                ])

    def write_row(self, row):
        with open(self.filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(row)