# Sequence and Mutagenesis Analysis: Disordered vs. Structured Proteins

During our biochemistry course, we briefly discussed "intrinsically disordered proteins". I was very curious about them because despite lacking a fixed 3D structure, they play crucial roles in cell regulation and signaling pathways (even p53 has large disordered regions!).

This project analyzes primary sequence attributes that distinguish intrinsically disordered proteins (IDPs) from stably folded, structured proteins. It also includes an in-silico mutagenesis experiment that directly tests how amino acid composition affects predicted disorder. 
[ All analyses use curated protein sets from **DisProt** and **PISCES** ]

- **Part 1:** Amino Acid Composition
- **Part 2:** Hydrophobicity vs. Absolute Mean Net Charge (Uversky Plot)
- **Part 3:** In-Silico Residue Swap Experiment (`metapredict`)

### Navigation
- For full dataset filtering, statistical tables, and plots, see **[Detailed Results](RESULTS.md)**.
- For background papers and how they helped with this project, see **[Literature Notes](LITERATURE.md)**.

*AI Usage Note: I used AI to learn and debug while writing code for this project, building on my prior Python knowledge. I reviewed and understand the code, statistics, and theoretical logic behind every step.*

---

## Main Learnings & Takeaways

### Parts 1 & 2: Sequence Composition and Charge-Hydropathy
- It was satisfying to see my dataset clearly reproduce foundational research from the papers I reviewed (Uversky et al., 2000; Dunker et al., 2001; Campen et al., 2008).
- It was also great to demonstrate what I had learnt in theory: polar, charged, and flexible/rigid-backbone residues (`P, S, K, E, Q, R, G`) are enriched in disordered proteins, whereas bulky hydrophobic, aromatic, and disulfide-forming residues (`V, I, L, F, W, Y, C`) are enriched in structured proteins.
- Interestingly, I observed that Histidine (`H`) was slightly enriched in my ordered proteins dataset compared to its TOP-IDP score. This is likely due to 6xHis purification tags present in crystallised PDB structures. 
- The charge-hydropathy plot clearly shows that disordered proteins have lower hydrophobicity and higher absolute mean net charge, preventing collapse into a stable hydrophobic core.

### Part 3: In-Silico Residue Swaps
- I was able to demonstrate in silico something intuitive from protein folding theory: it is harder to push disordered proteins toward order than it is to disrupt structured proteins toward disorder. 
- Even a small fraction (10%) of polar, charged, or Pro/Gly residues inserted into a folded protein disrupts hydrophobic core packing. Whereas scattering 10% hydrophobic residues across a disordered sequence lowers predicted disorder without easily forming a tight hydrophobic core.

---

## How to Run

1. Clone the repository and create a Python 3.12 virtual environment:
   ```bash
   git clone https://github.com/hera-tries-stuff/idp-project.git
   cd idp-project
   python3.12 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt








