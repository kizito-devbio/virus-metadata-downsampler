#!/usr/bin/env python3

"""
Hi Welcome, this is a script build for 
General Virus Metadata Downsampling

This script reads a virus metadata CSV file and performs random downsampling 
of genome sequences grouped by:
Country, Year, and Month (with --ym flag)
Country, Year, and ISO Week (with --yw flag)

You can customize:
Minimum genome length
Number of samples per group
Output filename base

It works for any virus metadata as long as it includes:
'Country'
'Collection_Date'
'Length'
and note if it does not have any, you can manually insert it to the script before running.
Thanks

"""
print("Getting Started")

import pandas as pd                  # For working with CSV data and DataFrames
import argparse                      # To allow input of custom options from terminal
import os                            # To check file paths and avoid errors
from datetime import datetime        # To add timestamps to output filenames to avoid overwriting
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)



# =======================
# Argument Parsing Setup
# =======================

parser = argparse.ArgumentParser(description='General Virus Metadata Downsampling')

# Define expected inputs and options for the script

parser.add_argument('--file', type=str, required=True,
                    help='Path to virus metadata CSV file (e.g., "zika_metadata.csv")')

parser.add_argument('--minlength', type=int, default=10795,
                    help='Minimum genome length to keep (default: 10795)')

parser.add_argument('--samples', type=int, default=2,
                    help='Max number of samples to keep per group (default: 2)')

parser.add_argument('--ym', action='store_true',
                    help='Run Country-Year-Month downsampling')

parser.add_argument('--yw', action='store_true',
                    help='Run Country-Year-Week downsampling')

parser.add_argument('--output', type=str, default='downsampled',
                    help='Base name for output files (no extension)')

# Parse arguments provided by the user at runtime

args = parser.parse_args()

print('Checking file exit')
# =======================
# File Check
# =======================
# Check that the file exists before trying to load it

if not os.path.exists(args.file):
    print(f" Error: File '{args.file}' not found.")
    exit(1)

print('Loading csv file...')
# =======================
# Load CSV File 
# =======================

df = pd.read_csv(args.file)  # Load metadata as DataFrame


print('Cleaning data up')
# =======================
# Clean the Data
# =======================
# Drop missing values in key columns

df = df[df['Collection_Date'].notna()]
df = df[df['Country'].notna()]

# Convert date string to datetime object

df['t'] = pd.to_datetime(df['Collection_Date'], errors='coerce')

# Remove rows with invalid dates (NaT = Not a Time)

df = df[df['t'].notna()]

# Keep only sequences with sufficient length

df = df[df['Length'] >= args.minlength]


print('Adding time columns')
# =======================
# Add Time Columns
# =======================
# Extract parts of date needed for grouping

df['y'] = df['t'].dt.year                 # Year
df['m'] = df['t'].dt.month                # Month
df['w'] = df['t'].dt.isocalendar().week  # ISO Week number
df['yw_year'] = df['t'].dt.isocalendar().year  # ISO Week Year (can differ from calendar year)

print('downsampling fraction')

# =======================
# Downsampling Function
# =======================
# This function randomly samples up to N rows from each group

def sample_group(x):
    return x.sample(n=min(args.samples, len(x)), random_state=None)

print('Timestamping output naming')

# =======================
# Timestamp for Output Naming
# =======================
# This ensures output files don’t get overwritten

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # e.g. '20250805_153000'

# Use base name + timestamp for file names

base_output = args.output



# =======================
# Downsample by Year-Month
# =======================

if args.ym:
    print("Running Country-Year-Month downsampling...")

    downsample_ym = (
        df.groupby(['Country', 'y', 'm'], group_keys=False)
          .apply(sample_group)
          .reset_index(drop=True)
    )

    ym_filename = f"{base_output}_ym_{timestamp}.csv"
    downsample_ym.to_csv(ym_filename, index=False)

    print(f"Saved: {ym_filename} ({len(downsample_ym)} rows)")



# =======================
# Downsample by Year-Week
# =======================

if args.yw:
    print("Running Country-Year-Week downsampling...")

    downsample_yw = (
        df.groupby(['Country', 'yw_year', 'w'], group_keys=False)
          .apply(sample_group)
          .reset_index(drop=True)
    )

    yw_filename = f"{base_output}_yw_{timestamp}.csv"
    downsample_yw.to_csv(yw_filename, index=False)

    print(f"Saved: {yw_filename} ({len(downsample_yw)} rows)")



# =======================
# Handle No Mode Selected
# =======================

if not args.ym and not args.yw:
    print("No downsampling mode selected. Use --ym, --yw, or both.")

