import csv

def read_fasta(file_path):
    sequences = {}
    with open(file_path, 'r') as file:
        sequence_id = None
        sequence_data = []
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                if sequence_id:
                    sequences[sequence_id] = ''.join(sequence_data)
                sequence_id = line[1:]  # Remove '>'
                sequence_data = []
            else:
                sequence_data.append(line)
        if sequence_id:
            sequences[sequence_id] = ''.join(sequence_data)
    return sequences

def write_csv(filepath, blast_results):
    """
    Writes all BLAST results to a CSV file.
    Each row contains all BLAST output columns.
    """
    if not blast_results:
        return

    # Use keys from the first result as header
    fieldnames = list(blast_results[0].keys())

    with open(filepath, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for result in blast_results:
            writer.writerow(result)