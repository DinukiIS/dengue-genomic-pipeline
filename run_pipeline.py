import os
import subprocess
from Bio import SeqIO

def clean_sequences(input_fasta, output_fasta):
    """Filters out low-quality sequences with too many gaps or ambiguous bases."""
    print("\n--- Step 1: Checking Sequence Quality ---")
    good_sequences = []
    
    for record in SeqIO.parse(input_fasta, "fasta"):
        n_count = record.seq.upper().count("N")
        n_percentage = n_count / len(record.seq)
        
        # If Ns make up less than 1% of the genome, keep it
        if n_percentage < 0.01:
            good_sequences.append(record)
            
    SeqIO.write(good_sequences, output_fasta, "fasta")
    print(f"Cleaned data: Kept {len(good_sequences)} sequences.")

def run_alignment(input_file, alignment_file):
    """Calls local Windows MAFFT bundle to align sequences."""
    print("\n--- Step 2: Running MAFFT Alignment ---")
    
    # Direct path to the mafft batch file inside your folder
    mafft_path = os.path.join("mafft-win", "mafft.bat")
    
    # Custom Windows syntax to execute a local binary and output to file
    cmd = f'"{mafft_path}" --auto {input_file} > {alignment_file}'
    print(f"Executing: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

def build_tree(alignment_file, tree_output_prefix):
    """Calls local Windows IQ-TREE executable to build the phylogenetic tree."""
    print("\n--- Step 3: Building Tree with IQ-TREE ---")
    
    # Direct path to the iqtree executable file inside your folder
    iqtree_path = os.path.join("iqtree-2.4.0-Windows", "bin", "iqtree2.exe")
    
    cmd = f'"{iqtree_path}" -s {alignment_file} -m TEST -pre {tree_output_prefix} -nt AUTO'
    print(f"Executing: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

if __name__ == "__main__":
    # Your file names from your folder view
    raw_data = "dengue_sequences.fasta"
    cleaned_data = "cleaned_sequences.fasta"
    aligned_data = "aligned_sequences.fasta"
    tree_prefix = "viral_tree"
    
    clean_sequences(raw_data, cleaned_data)
    run_alignment(cleaned_data, aligned_data)
    build_tree(aligned_data, tree_prefix)
    print("\nPipeline Complete! Tree file generated as viral_tree.treefile")