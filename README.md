# PARALLAX — Team DIBZ

## What it does

A React/TypeScript viewer for SPHEREx observations, with interactive wavelength views and evidence checks. It blocks unsupported scientific comparisons instead of treating mismatched wavelengths as temporal changes.

## Quickstart

```sh
python release/verify_assets.py && npm ci
npm run dev
npm run lint && npm run typecheck && npm test && npm run build
```

## Architecture & trade-offs

Use the [scientific-data release branch](https://github.com/arni1596/DIBZ-PARALLAX-2026/tree/release/rc2-collaboration) and [asset setup](release/PARALLAX_DATA_INSTALL.md). The 630 cleared runtime/test assets retain their original hashes; original Atlas FITS reproduction requires separate source products. All 55 unsupported M101 comparisons remain blocked. Do not claim independent variability, motion or discovery. [Rights](release/PARALLAX_ASSET_RIGHTS_SUMMARY.md) · [Credits](release/ATTRIBUTION.md) · [Historical source and team submission](submission/RC2/FINAL_RELEASE_HANDOFF.md).

## Live demo / proof

[Public exhibit](https://arni1596.github.io/projects/parallax/) · [Staged validation](release/PARALLAX_RELEASE_VALIDATION.md). Team contributions and scientific lineage are preserved in the linked release records.
