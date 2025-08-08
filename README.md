# Viral Metadata Downsampling Tool 

This script helps you randomly downsample viral sequence metadata from large datasets (like those from NCBI Virus), ensuring diverse representation across time and geography. It’s particularly useful for phylogenetic studies where you want to reduce dataset size while avoiding bias.

---

## What It Does

- Loads a full metadata `.csv` file (e.g., from NCBI Virus).
- Cleans the data by removing entries with:
  - Missing or invalid collection dates
  - Short sequences (below a set length threshold)
- Groups the cleaned data by:
  - Selecting minlength
  - Country + Year + Month 
  - Country + Year + Week or 
  - Both 
- Randomly selects a few samples per group (default is 2), to reduce dataset size **while preserving diversity**.
- Outputs the result as a new `.csv` file that you can use for sequence extraction or analysis.

---

## Requirements

- Python 3.x
- pandas (install via `pip install pandas`)

---

## How to Use

Open your terminal and run:

```bash
python downsample_metadata.py --input zika_metaset_csv.csv --output zika_downsampled_metadata.csv --ym --samples 2 --minlength 8000 

Note: the you must input the correct csv pathway that you want to downsample in the --input

## Author

Kizito Ibeojo Sylvester-Ali  
Bioinformatics and Genomics Pipeline Developer  
GitHub: [kizito-devbio](https://github.com/kizito-devbio)


## License

This project is licensed under the MIT License.  
See the [LICENSE](LICENSE) file for full details.

