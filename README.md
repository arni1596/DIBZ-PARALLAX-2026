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

## Verification

```text
$ npm test
> parallax-m101-explorer@0.2.0 test
> node --test tests/*.test.mjs

1..65
# tests 65
# suites 0
# pass 65
# fail 0
# cancelled 0
# skipped 0
# todo 0
# duration_ms 5414.587209
```

```text
$ python3 -m unittest discover -s tests -p test_rdra_pipeline.py -v
test_missing_flags_fails (test_rdra_pipeline.RdraPipelineTests.test_missing_flags_fails) ... ok
test_missing_timestamp_fails (test_rdra_pipeline.RdraPipelineTests.test_missing_timestamp_fails) ... ok
test_noninteger_flags_fail (test_rdra_pipeline.RdraPipelineTests.test_noninteger_flags_fail) ... ok
test_preparation_reproduces_versioned_assets_offline (test_rdra_pipeline.RdraPipelineTests.test_preparation_reproduces_versioned_assets_offline) ... ok
test_real_slice_roundtrip_and_quality (test_rdra_pipeline.RdraPipelineTests.test_real_slice_roundtrip_and_quality) ... ok
test_variance_shape_fails (test_rdra_pipeline.RdraPipelineTests.test_variance_shape_fails) ... ok
test_wrong_units_fail (test_rdra_pipeline.RdraPipelineTests.test_wrong_units_fail) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.772s

OK
```

`npm run typecheck`, `npm run lint`, and `npm run build` also completed successfully in the same session. Atlas original-FITS reproduction tests need extra local products under `.local-data/atlas/` and were not run here.

Live exhibit: https://arni1596.github.io/projects/parallax/
