# Detailed Results

## Dataset and Filtering (`clean_data.py`)

Raw data from DisProt (`data/raw_disprot.json`) and PISCES (`data/raw_pisces.fasta`) were filtered and combined into `data/cleaned_proteins.csv` (**12,406 proteins total**):

- **Disordered group (`n = 532`, DisProt):** Non-obsolete entries with `disorder_content_pure >= 0.50`, length `>= 40` residues, containing only the 20 standard amino acids, deduplicated.
- **Structured group (`n = 11,874`, PISCES):** Pre-culled at 30% sequence identity, X-ray resolution `<= 2.2 Å`, R-factor `<= 0.25`, no chain breaks, length `>= 40` residues, containing only the 20 standard amino acids. Four exact sequence overlaps with DisProt were removed to keep the two groups strictly separate.

---

## Key Results (`analysis.ipynb`)

### 1. Amino Acid Composition Enrichment

Per-residue amino acid percentages were computed with Biopython (`ProteinAnalysis`) and compared between disordered and structured proteins using **two-sided Mann-Whitney U tests with Bonferroni correction** (`alpha = 0.05 / 20 = 0.0025`).

- **Top disorder-enriched residues:** `P` (+2.10%), `S` (+2.05%), `K` (+1.98%), `E` (+1.88%), `Q` (+1.26%) — polar, charged, and helix-breaking residues that favor solvent exposure and backbone flexibility.
- **Top structure-enriched residues:** `L` (-2.25%), `I` (-2.05%), `V` (-1.74%), `F` (-1.28%), `Y` (-1.17%) — bulky aliphatic and aromatic hydrophobic residues that drive core packing.
- **Agreement with literature:** The observed enrichment differences correlate strongly with the Campen et al. (2008) TOP-IDP disorder propensity scale (**Spearman rho = 0.824, p = 8.11e-06**).
- **Interesting observation:** Histidine (`H`) was slightly enriched in our ordered proteins dataset (-0.78%), even though it is not strongly order-promoting in TOP-IDP. This is likely an experimental artifact from recombinant 6xHis affinity purification tags present in crystallized PDB constructs.

![Amino acid enrichment comparing DisProt disordered proteins and PISCES structured proteins](figures/aa_enrichment.png)

---

### 2. Hydrophobicity and Absolute Net Charge (Uversky Plot)

Following Uversky et al. (2000), mean hydrophobicity (Kyte-Doolittle GRAVY) and mean absolute net charge per residue at pH 7.0 were computed across all 12,406 proteins and compared with **two-sided Mann-Whitney U tests**:
- **Mean GRAVY:** `-0.811` (disordered) vs. `-0.314` (structured), `p = 4.94e-152`.
- **Mean absolute charge per residue:** `0.060` (disordered) vs. `0.031` (structured), `p = 1.63e-27`.
Disordered proteins cluster toward lower hydrophobicity and higher net charge, since electrostatic repulsion and weak hydrophobic driving force prevent the formation of a stable core.

To avoid visual overplotting from the larger structured dataset, the scatter plot below shows all 532 disordered proteins alongside an equal random subsample of 532 structured proteins (`random_state=42`). 

![Uversky charge-hydropathy scatter plot](figures/uversky_plot.png)

---

### 3. In-Silico Residue Swap Experiment (`metapredict`)

To test whether these compositional rules directly drive predicted disorder, 50 disordered proteins and 50 ordered proteins (`random_state=42`) underwent targeted 10% residue swaps:

- **Disorder-promoting pool:** `P, S, K, E, Q, R, G`
- **Order-promoting pool:** `V, I, L, F, W, Y, C` 
*(Seven canonical disorder-promoting and seven canonical order-promoting residues were selected following Dunker et al., 2001 and the TOP-IDP scale, Campen et al., 2008, excluding intermediate or context-dependent residues such as A, N, T, M, D, and H)*

For each protein, 10% of sequence length was swapped from its native pool into the opposite pool, and compared against a **10% random mutation control** (exact same number of mutations to any other standard amino acid) on the same sequences.
Per-residue disorder scores were predicted with `metapredict`, then the mean was found for the entire protein and evaluated using **paired Wilcoxon signed-rank tests**:

| Group (n = 50) | Wildtype Mean | Random Mutant Mean (Change) | Targeted Swap Mean (Change) | Wilcoxon p (Swap vs. Wildtype) | Wilcoxon p (Swap vs. Random) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Disordered (`Disorder -> Order`) | 0.636 | 0.596 (-0.040) | 0.391 (-0.245) | 7.64e-14 | 3.40e-11 |
| Ordered (`Order -> Disorder`) | 0.158 | 0.152 (-0.006) | 0.627 (+0.469) | 1.78e-15 | 1.78e-15 |

- **Targeted swaps strongly outperform random mutations** in both directions. Particularly, in disordered proteins, random 10% mutations caused a small decrease in predicted disorder (-0.040, `p = 7.52e-06`), likely because uniform random substitutions slightly reduce their heavily skewed original composition. Targeted hydrophobic swaps produced a 6x larger drop (-0.245).
- **Asymmetry between breaking and inducing order:** Pushing ordered proteins toward disorder (+0.469, increasing predicted disorder in all 50 proteins and pushing the group mean above the 0.5 disorder threshold) had nearly twice the magnitude of pushing disordered proteins toward order (-0.245). Introducing charged/polar residues or Pro/Gly kinks into 10% of hydrophobic sites strongly disrupts cooperative core packing, whereas scattering 10% hydrophobic residues into an IDP lowers disorder without easily creating a folded core.

![In-silico 10% residue swap experiment compared against random mutations](figures/swap_experiment.png)
