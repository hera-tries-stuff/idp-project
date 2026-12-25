## Primary Literature Review (Annotated Bibliography)

1. **‘Intrinsically disordered protein’, Dunker et al. (2001):**
   - Experimental identification of disordered proteins/regions using NMR and CD spectroscopy, protease digestion and missing X-ray coordinates. Compared amino acid composition and sequence attribute values such as flexibility, aromaticity etc. between datasets of disordered and ordered proteins.
   - **Role in My Project:** Provides the main hypothesis for which amino acids significantly enriched or depleted in disordered proteins and defines our swap pools. Defined disorder-promoting residues (`A, R, G, Q, S, P, E, K`) and order-promoting residues (`W, C, F, I, Y, V, L, N`), with `H, M, T, D` as neutral/ambiguous.

2. **Why are "natively unfolded" proteins unstructured under physiologic conditions?, Uversky, Gillespie & Fink (2000):**
   - Comparing data between a group of native proteins (small globular proteins) and natively unfolded proteins verified by experimental methods. Plotted absolute mean net charge against mean hydrophobicity (charge–hydropathy plot). Showed that low hydrophobicity (less driving force for compact core) and high absolute net charge (`E, K, R, D`) (increased electrostatic repulsion) leads to “natively unfolded” conformation.
   - **Role in My Project:** Justifies calculating GRAVY (hydrophobicity) and net charge at pH 7 alongside residue percentages.

3. **TOP-IDP-scale: A new amino acid scale measuring propensity for intrinsic disorder, Campen et al. (2008):**
   - Developed the TOP-IDP scale, for the discrimination of order and disorder by analysis of 517 amino acid attributes. Assigns fixed numerical scores and ranks `P, E, S, Q, K, A, G` at the disorder-promoting extreme and `W, F, Y, I, M, L, V, N, C` at the order-promoting extreme.
   - **Role in My Project:** Gives an independent quantitative ranking to compare against our observed amino acid enrichment differences (`mean_disordered_pcnt - mean_structured_pcnt`) across the 20 residues using Spearman's rank correlation.

4. **DisProt in 2024: improving function annotation of intrinsically disordered proteins, Aspromonte et al. (2024):**
   - **Role in My Project:** Serves as the source and inclusion standard (`disorder_content >= 0.50`) for our disordered protein group (532 proteins)

5. **PISCES: a protein sequence culling server, Wang & Dunbrack (2003):**
   - **Role in My Project:** Serves as the source of our structured protein group 

6. **Metapredict: a fast, accurate, and easy-to-use predictor of consensus disorder and structure, Emenecker, Griffith & Holehouse (2021):**
   - A deep-learning disorder predictor that rapidly predicts per-residue disorder probabilities (from 0 to 1) directly from primary amino acid sequence.
   - **Role in My Project:** Used in part 3 to predict mean per-residue disorder scores for wildtype, 10% random-mutated, and 10% targeted-swap sequences

