# PARALLAX

PARALLAX is a local explorer for authentic SPHEREx infrared observations of M101, R Draconis, and 3I/ATLAS. It shows native pixels, quality masks, and recorded source identity, and it keeps unsupported wavelength and time comparisons blocked.

## Run It Locally

```bash
git clone https://github.com/arni1596/DIBZ-PARALLAX-2026.git
cd DIBZ-PARALLAX-2026
npm ci && npm run dev
```

Open http://127.0.0.1:5173/. The clone includes the cleared scientific assets. No API keys are required.

## How It Works & Trade-offs

The browser loads packaged numerical buffers, previews, and manifests. It never fetches live archive FITS and never fills missing or flagged pixels. SHA-256 checks reject altered files instead of substituting a fallback image.

M101 has 102 wavelength channels. Those layers are spectral positions, not dates. The dated M101 gallery shows independent native views. All 55 temporal pairs stay disabled because wavelength compatibility and image alignment are not established. R Draconis inspection reports IMAGE, VARIANCE, and FLAGS for a selected pixel; flagged core pixels stay excluded. 3I/ATLAS views show four archived cutouts and a predicted position, not a measured detection.

Trade-offs: the app is a static local build, so a visitor needs Node and the packaged assets. Display stretches change appearance only. Side-by-side views are not registered comparisons. Wavelength labels taken from visualization metadata stay marked unverified for calibration. The public exhibit at https://arni1596.github.io/projects/parallax/ is a credited image page; the full viewer runs from this repository.

## Source data and reproduction

I contributed to scientific validation and release integration as part of Team DIBZ. The [public exhibit](https://arni1596.github.io/projects/parallax/) shows a credited M101 observation. The local viewer provides the numerical investigation and comparison safeguards.

| Product | Source and transformation | Boundary |
| --- | --- | --- |
| M101 spectrum | [IRSA demo FITS](https://irsa.ipac.caltech.edu/data/demos/notebooks/spherex/M101_irsa.fits); 102 channels with image, variance and flag arrays matched to the parent | Demonstration data. No archive release or DOI assigned |
| Dated M101 field, R Draconis and 3I/ATLAS | SPHEREx QR2 public archive images and recorded cutouts; versioned native pixels, quality masks and display previews | Treat dated views independently. An ephemeris marker is a prediction |

See [attribution](release/ATTRIBUTION.md), the [source-data setup](release/PARALLAX_DATA_INSTALL.md), and a [reviewer walkthrough](docs/portfolio-walkthrough.md).

## Verification

Supported setup uses Node 24 and Python 3.12 or later. Run these checks from the repository root.

```bash
npm ci
python release/verify_assets.py
python -m unittest discover -s tests -p test_release_assets.py
npm test
npm run lint
npm run build
```

The R Draconis FITS fixture suite uses NumPy, Astropy and Pillow from `requirements-ci.txt`. Atlas original-FITS reproduction is separate and needs the exact retained source products described in the source-data setup. A missing parent is a setup failure.
