# Datasets

Datasets are not versioned (see [ADR 0001](../docs/decisions/0001-repository-structure.md)). This file is the only tracked file in `data/`. Original archives from the course page are kept in `data/archives/` and extracted next to them.

| Assignment | Folder                                                     | Source archive                                                                | SHA-256 of the archive                                             |
| ---------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| INL1       | `data/inl1-fifa18/` (4 CSV files)                          | `FIFA18_players_database.zip`                                                 | `34df4bd41119ebe1796524b8c5f81a90a7252084e2a1ee8e2bf4a90f9fb38ae2` |
| INL2       | `data/inl2-market-segmentation/` (`Customer Data.csv`)     | `Market_Segmentation.zip`                                                     | `fdeec6b8f50cc6223d63e4705922618cc37b98d9afc7e488f991899732b36322` |
| INL3       | none: MNIST is loaded by `tensorflow.keras.datasets.mnist` | `Assignment3_Template.zip` (notebooks only, extracted to `inl3-*/templates/`) | `08096c3f2af0dd96a0bb4c05ad11ac074207dd16e1b59a4a3d5c4f5b3d2a9a6e` |

## Setup on a fresh clone

1. Download the three archives from the course page (links in each assignment's brief on the course site) into `data/archives/`.
1. Extract:
   ```bash
   unzip data/archives/FIFA18_players_database.zip -d data/inl1-fifa18
   unzip data/archives/Market_Segmentation.zip -d data/inl2-market-segmentation
   ```
1. Verify: `sha256sum data/archives/*.zip` matches the table above.

Treat extracted files as immutable: cleaning happens in code, never by editing the CSV.
