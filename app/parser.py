import pandas as pd
from time import sleep


def parse_csv(file_path, update_progress):
	"""
	Pretend to parse a CSV row by row.
	update_progress is a function we call to update DB progress.
	"""
	df = pd.read_csv(file_path, chunksize=100)  # read in chunks
	total_rows = sum(1 for _ in open(file_path)) - 1
	processed = 0

	data = []
	for chunk in df:
		records = chunk.to_dict(orient="records")
		data.extend(records)
		processed += len(records)
		progress = int((processed / total_rows) * 100)
		update_progress(progress)
		sleep(0.2)  # simulate heavy processing

	return data


