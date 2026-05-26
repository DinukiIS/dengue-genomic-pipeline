# Dengue Virus Genomic Pipeline (Sri Lanka)

An automated Python-based bioinformatics pipeline to perform quality control, sequence alignment, and phylogenetic reconstruction of Dengue Virus sequences isolated in Sri Lanka between 2004 and 2014.

## Project Structure
* `dengue_sequences.fasta` - Raw viral sequences from GenBank.
* `metadata.csv` - Sequence metadata (Collection dates, host info, location).
* `run_pipeline.py` - Core Python script orchestrating the pipeline.
* `cleaned_sequences.fasta` - Filtered sequences (low-quality data removed).
* `aligned_sequences.fasta` - Multiple sequence alignment via MAFFT.
* `viral_tree.treefile` - Maximum Likelihood phylogenetic tree via IQ-TREE.
* `dengue_tree_visualization.png` - Color-coded tree visualization by collection year.

## Analysis Steps
1. **Quality Control:** Filters out any sequence containing more than 1% ambiguous bases ("N"s) using Biopython.
2. **Alignment:** Aligns genomes dynamically using a localized Windows MAFFT bundle.
3. **Phylogeny:** Reconstructs a Maximum Likelihood tree using ModelFinder and IQ-TREE.
4. **Visualization:** Tree branches were color-coded using iTOL based on chronological collection years (2004=Red, 2009=Blue, 2012=Green, 2014=Orange).