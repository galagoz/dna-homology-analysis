def run_blast(probes_dict, reference_genome):
    import subprocess
    import os

    # Convert probes dict to FASTA string
    probes_fasta = dict_to_fasta(probes_dict)

    # Create a temporary file to store the probes
    with open("temp_probes.fasta", "w") as f:
        f.write(probes_fasta)

    # Run the BLAST command
    blast_command = [
        "blastn",  # Assuming blastn is installed and in the PATH
        "-query", "temp_probes.fasta",
        "-db", reference_genome,
        "-outfmt", "6",  # Tabular output
        "-out", "blast_results.txt"
    ]

    try:
        subprocess.run(blast_command, check=True)
    except subprocess.CalledProcessError as e:
        return f"Error running BLAST: {e}"

    # Read the results
    with open("blast_results.txt", "r") as result_file:
        results = result_file.readlines()

    # Clean up temporary files
    os.remove("temp_probes.fasta")
    os.remove("blast_results.txt")

    return results

def dict_to_fasta(probes_dict):
    """
    Converts a {header: sequence} dict to FASTA formatted string.
    """
    fasta_str = ""
    for header, seq in probes_dict.items():
        fasta_str += f">{header}\n{seq}\n"
    return fasta_str

def parse_blast_results(blast_lines):
    """
    Parses BLAST tabular output (outfmt 6).
    Returns a list of dicts with relevant metrics.
    """
    results = []
    for line in blast_lines:
        fields = line.strip().split('\t')
        if len(fields) < 12:
            continue  # skip incomplete lines
        result = {
            "query_id": fields[0],
            "subject_id": fields[1],
            "percent_identity": float(fields[2]),
            "alignment_length": int(fields[3]),
            "mismatches": int(fields[4]),
            "gap_opens": int(fields[5]),
            "q_start": int(fields[6]),
            "q_end": int(fields[7]),
            "s_start": int(fields[8]),
            "s_end": int(fields[9]),
            "evalue": float(fields[10]),
            "bit_score": float(fields[11])
        }
        results.append(result)
    return results