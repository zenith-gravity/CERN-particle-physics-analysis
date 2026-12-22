# Chasing Ghosts: Finding Particle Resonances in CERN Collision Data

**Scientific Data Analytics | Power BI | Power Query | DAX | Data Modeling**

A Fall 2026 analytics project by Melissa Suda Holtmann, examining how dielectron and dimuon events differ in curated CMS collision data from 2010. The project demonstrates how business intelligence tools can make complex scientific datasets accessible through interactive visual exploration.

![Resonance analysis dashboard](images/cern-preview.png)

## Research question

How do electron-pair and muon-pair events compare in their invariant-mass distributions, and what patterns are visible around known particle resonance regions?

## Key results

- Processed **200,000 source records**, retaining **199,915** after removing 85 dielectron records with invalid invariant mass.
- Built a unified event-level fact table and a star-schema semantic model for interactive filtering.
- Compared invariant mass, charge-pair composition, transverse momentum, energy and pseudorapidity across channels.
- Developed two interactive Power BI report pages: resonance analysis and particle characteristics.

| Project-defined mass region | Window (GeV) | Dielectron (n = 99,915) | Dimuon (n = 100,000) |
|---|---:|---:|---:|
| J/ψ | 2.9–3.3 | 1,741 (1.74%) | 11,707 (11.71%) |
| Upsilon | 8.5–11 | 6,525 (6.53%) | 12,514 (12.51%) |
| Z | 80–100 | 7,936 (7.94%) | 446 (0.45%) |

The combined sample contains 119,183 opposite-charge pairs (59.62%). These results describe the selected educational samples, not the underlying production or branching probabilities of particles.

## Data sources

Two CMS educational datasets are provided through the CERN Open Data Portal. Both contain 100,000 records, with measurements recorded in 2010.

- Thomas McCauley (2014). [Events with two electrons from 2010](https://opendata.cern.ch/record/304). DOI: [10.7483/OPENDATA.CMS.PCSW.AHVG](https://doi.org/10.7483/OPENDATA.CMS.PCSW.AHVG).
- Thomas McCauley (2014). [Events with two muons from 2010](https://opendata.cern.ch/record/303). DOI: [10.7483/OPENDATA.CMS.4M97.3SQ9](https://doi.org/10.7483/OPENDATA.CMS.4M97.3SQ9).

Both are released under CC0 1.0. See [data documentation](data/README.md) for fields and reproduction notes. CERN and CMS do not endorse this independent educational project.

## Analytical workflow

![Data preparation workflow](images/data-workflow.png)

1. Import both CSV files into Power Query and normalize column names and types.
2. Exclude records with invalid invariant mass rather than impute artificial zeros.
3. Add channel, charge-pair and mass-region classifications.
4. Append both channels into an event-level fact table.
5. Connect dimensions for channel, charge-pair classification and mass region.
6. Use DAX KPIs, distributions and interactive filtering to compare the channels.

![Star schema](images/star-schema.png)

## Visual analysis

The invariant-mass distribution and focused windows show differences in the selected samples. The dimuon sample has higher shares near J/ψ and Upsilon; the dielectron sample has a higher share in the Z window.

![Invariant-mass distribution](images/invariant-mass.png)

The second report page provides supporting kinematic comparisons:

![Particle characteristics dashboard](images/particle-characteristics.png)

## Repository guide

| Path | Contents |
|---|---|
| [dashboard/CERN.pbix](dashboard/CERN.pbix) | Interactive Power BI project |
| [data/](data/) | Source CSV files and data documentation |
| [images/](images/) | Actual report screenshots and model diagrams |
| [research/](research/) | Original final project report |
| [validation/](validation/) | Supplemental, independently authored CSV validation script |

## Reproduce the analysis

1. Clone or download this repository.
2. Open dashboard/CERN.pbix in Power BI Desktop for Windows.
3. To refresh the data, open Transform data and edit the CSV source paths to point to the files in the data directory. Power BI may also prompt for a data source permission update.
4. Apply changes and refresh the report.
5. Explore the channel slicer, resonance windows and supporting particle-characteristics page.

The original PBIX was not run outside Power BI during preparation of this repository. Verify the refresh on your own machine before publishing.

An optional supplemental Python check reproduces the raw CSV event counts, opposite-charge totals and mass-window counts using only the standard library. Run it from the repository root:

```bash
python validation/check_counts.py
```

## Limitations and next steps

These CMS datasets were curated for outreach and education, not complete physics analysis. Mass windows are descriptive; an event within a window is not proof of a particular particle decay. No signal/background fit, detector correction, systematic uncertainty analysis or discovery significance was performed.

Future work could compare background fits and uncertainties using Python, R or ROOT, while preserving Power BI as the exploration and communication layer.

## Skills demonstrated

Power Query ETL · Data quality · Dimensional modeling · DAX · Exploratory analytics · Scientific data visualization · Business intelligence · Technical communication
