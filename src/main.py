def main():
    import os
    from blast.blast_runner import run_blast, parse_blast_results
    from analysis.similarity import SimilarityAnalyzer
    from utils.file_io import read_fasta, write_csv

    # Define the path to the input data and output results
    probes_file = os.path.join('data', 'probes.fasta')
    results_file = os.path.join('results', 'results_table.csv')

    # Read DNA probes from the FASTA file
    probes = read_fasta(probes_file)

    # Run BLAST against the reference genome
    blast_lines = run_blast(probes, reference_genome='/home/gokberk/Documents/MPI/seq_homology_analysis/ncbi_dataset/ncbi_dataset/data/GCF_028858775.2/chimp_genome_db')

    # Parse BLAST results into dictionaries
    blast_results = parse_blast_results(blast_lines)

    # Analyze the similarity and divergence from the BLAST results
    analyzer = SimilarityAnalyzer(blast_results)
    similarity_data = analyzer.calculate_similarity()

    # Write all BLAST results to CSV
    write_csv(results_file, blast_results)

    print("Analysis complete. Results saved to:", results_file)

if __name__ == "__main__":
    main()