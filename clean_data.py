import json
import pandas as pd
from Bio import SeqIO

BASIC_AA = set("ACDEFGHIKLMNPQRSTVWY")
MIN_LENGTH = 40


def valid_sequence(seq):
    #checks the min length and keeps only basic 20 amino acids
    return len(seq) >= MIN_LENGTH and set(seq).issubset(BASIC_AA)


def load_disprot(json_path):
    #opens the file in read mode and calls the opened file 'f'
    #using with also closes the file once done
    with open(json_path, "r") as f:
        #uses json module to parse f into Python dictionary stored in raw
        raw = json.load(f)

    #takes value of data key in raw dict
    entries = raw["data"] 

    records = []
    unique_seqs = set()

    for entry in entries:
        if entry.get("obsolete", False):
            continue

        disorder_content = entry.get("disorder_content_pure")
        if disorder_content is None or float(disorder_content) < 0.50:
            continue

        seq = entry.get("sequence", "").strip().upper()
        if not valid_sequence(seq) or seq in unique_seqs:
            continue

        unique_seqs.add(seq)
        records.append({
            "protein_id": entry.get("disprot_id"),
            "group": "disordered",
            "length": len(seq),
            "disorder_content": round(float(disorder_content), 4),
            "sequence": seq,
        })

    return records, unique_seqs


def load_pisces(fasta_path, disprot_seqs):
    records = []
    unique_seqs = set()

    for record in SeqIO.parse(fasta_path, "fasta"):
        seq = str(record.seq).strip().upper()

        #skips invalid sequences, duplicates, or any exact match with disprot seq
        if not valid_sequence(seq) or seq in unique_seqs or seq in disprot_seqs:
            continue

        unique_seqs.add(seq)
        records.append({
            "protein_id": record.id,
            "group": "structured",
            "length": len(seq),
            "disorder_content": 0.0,
            "sequence": seq,
        })

    return records


if __name__ == "__main__":
    disordered_records, disprot_seqs = load_disprot("data/raw_disprot.json")
    ordered_records = load_pisces("data/raw_pisces.fasta", disprot_seqs)

    df = pd.DataFrame(disordered_records + ordered_records)
    df.to_csv("data/cleaned_proteins.csv", index=False)

    print(f"Disordered proteins kept: {len(disordered_records)}")
    print(f"Structured proteins kept: {len(ordered_records)}")
    print(f"Saved total {len(df)} proteins to data/cleaned_proteins.csv")