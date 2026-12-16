import pandas as pd
import argparse

parser = argparse.ArgumentParser(description="find & multiply most common files in a cr-separated list")
parser.add_argument("filename", help="Path to the file to read")
args = parser.parse_args()

df = pd.read_csv(args.filename, header=None, names=['ID'])

top3 = df['ID'].value_counts().head(3).index.tolist()

print(top3)

mult = 1
for value in top3:
	mult *= value

print(f"Mult = {mult}")