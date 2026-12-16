import pandas as pd
from math import prod
import argparse

parser = argparse.ArgumentParser(description="find & multiply least common values in a cr-separated list")
parser.add_argument("filename", help="Path to the file to read")
args = parser.parse_args()

df = pd.read_csv(args.filename, header=None, names=['ID'])

bottom3 = df['ID'].value_counts().tail(3).index.tolist()

print(bottom3)

mult = prod(bottom3)

print(f"Mult = {mult}")
