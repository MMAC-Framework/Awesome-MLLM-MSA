# Pass 2 Wanted

Use the `pass2-wanted` label and the Add Benchmark or Errata forms. Do not infer missing protocols or metrics.

## Open Gaps

- [ ] CMU-MOSI complete aligned table
- [ ] CMU-MOSEI complete aligned table
- [ ] OV-MERD / MER-Caption metadata
- [ ] MMSD / MMSD2.0 metadata
- [ ] HFM metadata
- [ ] Memotion / Memotion 2 metadata
- [ ] UR-FUNNY metadata
- [ ] MUStARD metadata
- [ ] Missing TTA/continual-learning AIA/BWT rows

## Isolation Rule

The SemMSA intra-modal missingness tables live under `data/leaderboards.json` → `missing_modality_intramodal` and must never be merged into complete-modality tables.
