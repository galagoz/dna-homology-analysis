# DNA Homology Analysis

This project performs DNA sequence homology analysis by mapping human DNA probes to great ape genomes using the BLAST tool. It identifies rates of sequence similarity and divergence, and generates a results table for further analysis.

## Project Structure

```
dna-homology-analysis
├── src
│   ├── main.py               # Entry point of the application
│   ├── blast
│   │   └── blast_runner.py   # Executes the BLAST tool
│   ├── analysis
│   │   └── similarity.py      # Analyzes similarity and divergence
│   ├── data
│   │   └── probes.fasta       # Input DNA probes in FASTA format
│   ├── results
│   │   └── results_table.csv   # Output results in CSV format
│   └── utils
│       └── file_io.py         # Utility functions for file operations
├── requirements.txt           # Project dependencies
├── README.md                  # Project documentation
└── .gitignore                 # Files to ignore in version control
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd dna-homology-analysis
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Prepare your DNA probes in the `src/data/probes.fasta` file in FASTA format.
2. Run the main application:
   ```
   python src/main.py
   ```
3. The results will be saved in `src/results/results_table.csv`.

## Functionality

- **BLAST Mapping**: The application uses the `blast_runner.py` to execute the BLAST tool and map the DNA probes to reference genomes.
- **Similarity Analysis**: The `similarity.py` module calculates the similarity and divergence rates based on the BLAST results.
- **File Handling**: Utility functions in `file_io.py` facilitate reading from FASTA files and writing results to CSV format.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.