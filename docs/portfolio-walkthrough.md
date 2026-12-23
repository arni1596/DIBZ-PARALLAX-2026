# How to review PARALLAX

## Thirty seconds

Team DIBZ built an explorer for SPHEREx infrared observations. I contributed to identifying source products, checking scientific safeguards and integrating the release. A reviewer can inspect the original pixel values, uncertainty and flags. The interface withholds comparisons when wavelengths or image registration cannot support them.

## Two-minute walkthrough

1. Start with **M101**. Change the spectral channel and note that wavelengths are different parts of the same demonstration cube, not dates. The cube was obtained as an IRSA demo FITS file and its byte identity was verified, but the archive release and DOI are unknown. The derivative lineage records direct comparisons of the image, variance and flag arrays against that parent. Display stretch changes the mapping from values to brightness.
2. Open **R Draconis**. Use the observation viewer to inspect the native pixel and its variance and flags. A screened core remains unavailable for interpretation. The native observations were obtained from public IRSA Quick Release 2 image products; the retained product identifiers and masks make the result traceable.
3. Open the **dated M101 field**. Explain that visually similar views can differ in bandpass, detector response or registration. The 55 pairs remain off until those conditions are supported. A comparison is never inferred from matching thumbnail dimensions.
4. In **3I/ATLAS**, separate the four dated archive cutouts from the predicted position. The viewer cannot confirm a detection or measure a trajectory. Review the original-source prerequisites before attempting FITS-level reproduction.

## Why this viewer uses packaged assets

The archive is the source, but the browser reads reviewed buffers and manifests. That keeps a stable dataset for review and makes integrity checks possible without calling an arbitrary-coordinate service. An alternative would fetch FITS on demand and solve alignment at runtime. That would require a separate archive-access strategy, calibration and registration checks, and substantially more validation.

## Reproduce a claim

Run the verifier and tests from a clean checkout using the commands in the README. Open the viewer and compare science labels with the observation manifest. The checksum verifier tests whether the distributed bytes match the release manifest. It cannot establish the scientific validity of a comparison. Use the [asset attribution](../release/ATTRIBUTION.md), [derivative lineage](../release/DERIVATIVE_LINEAGE.json) and [source-data prerequisites](../release/PARALLAX_DATA_INSTALL.md) for the respective evidence.

**Why distinguish variance from a flag?** Variance is a numerical uncertainty estimate. A flag signals a data-quality condition, such as a pixel that should be excluded even if a value was delivered.

**What would make a time comparison defensible?** Document compatible spectral response and calibration, register the maps to a shared coordinate system, propagate masks and uncertainties, and test the registration and photometry with known controls.
