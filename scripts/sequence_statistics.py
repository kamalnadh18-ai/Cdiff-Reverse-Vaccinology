
from collections import Counter
import argparse
import pandas as pd
from Bio import SeqIO


def sequence_statistics(input_file, output_file):

    results = []

    for record in SeqIO.parse(input_file, "fasta"):

        sequence = str(record.seq).upper()
        length = len(sequence)
        composition = Counter(sequence)

        results.append({
            "Sequence_ID": record.id,
            "Length": length,
            "Unique_Residues": len(composition),
            "Unknown_Residues": composition.get("X", 0)
        })

    df = pd.DataFrame(results)

    if df.empty:
        print("No sequences found.")
        return

    df.to_csv(output_file, index=False)

    print("Total sequences:", len(df))
    print("Average length:", df["Length"].mean())
    print("Minimum length:", df["Length"].min())
    print("Maximum length:", df["Length"].max())
    print("Results saved to:", output_file)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("input", help="Input FASTA file")
    parser.add_argument("output", help="Output CSV file")

    args = parser.parse_args()

    sequence_statistics(args.input, args.output)
