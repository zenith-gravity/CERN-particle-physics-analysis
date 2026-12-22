# Data sources and dictionary

| Local file | CERN record | DOI | Source rows |
|---|---|---|---:|
| dielectron(1).csv | https://opendata.cern.ch/record/304 | 10.7483/OPENDATA.CMS.PCSW.AHVG | 100,000 |
| dimuon(1).csv | https://opendata.cern.ch/record/303 | 10.7483/OPENDATA.CMS.4M97.3SQ9 | 100,000 |

Both datasets were released by Thomas McCauley (2014) through the CERN Open Data Portal using CMS data from 2010 under Creative Commons Zero v1.0 Universal (CC0-1.0). Cite both DOIs when reusing the data. These educational selections do not support a full physics analysis and CERN/CMS do not endorse resulting analyses.

## Fields

| Field | Meaning |
|---|---|
| Run, Event | Source event identifiers |
| E1, E2 | Particle energy (GeV) |
| px, py, pz (1 and 2) | Momentum components (GeV in CERN's convention) |
| pt1, pt2 | Transverse momentum (GeV in CERN's convention) |
| eta1, eta2 | Pseudorapidity |
| phi1, phi2 | Azimuthal angle (radians) |
| Q1, Q2 | Particle charges |
| M | Supplied two-particle invariant mass (GeV) |
| Type | Dimuon-only reconstruction category (tracker/global) |

The raw files retain their original names and headers (including whitespace in px1). No synthetic mass values are added. The analytical model excludes 85 non-finite dielectron invariant masses. The derived channel, charge pair and project-defined resonance-window fields are created during preparation, not supplied by CERN.
