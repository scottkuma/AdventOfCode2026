import pandas as pd
from math import prod
import argparse

parser = argparse.ArgumentParser(description="find & multiply most common values in a cr-separated list")
parser.add_argument("filename", help="Path to the file to read")
args = parser.parse_args()

df = pd.read_csv(args.filename, header=None, names=['ID'])

top3 = df['ID'].value_counts().head(3).index.tolist()

print(top3)

mult = prod(top3)

print(f"Mult = {mult}")
