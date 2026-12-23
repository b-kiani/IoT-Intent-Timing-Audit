# IoT intent and evidence timing · Numerical audits

## Hindsight cutoff ceilings on the rotated panel

[Download cutoff_ceilings.py](cutoff_ceilings.py) and extract [the provider audit](IoT_Provider_Audit_v11.zip) into a clean directory. Place the script next to transfer.py and transfer11.zip. Run **python -B verify.py** and then **python -B cutoff_ceilings.py** from that directory using CPython 3.12 with assertions enabled. These commands need no network access. The second command creates cutoff_ceilings.csv and cutoff_curve.csv and will replace existing files of those names.

The sweep uses test labels and nine frozen sets of scores. The 66-proposal cap is a shared upper bound on 1,107 matched controls. Actual proposal counts can differ due to score ties. A single cutoff across services differs from a separate cutoff per service and from the family-specific transferred cutoffs. The maximum is descriptive. No model is trained here. TAPIR attribution and data terms appear in the provider package.

SHA-256 of the original Python file **6fd26d26748107bc5eb7c63f49c81111ac3f6a9fb5b71f32c127e378e09e8672**

## Cross-family calibration and matched omissions • Version 11

[Download the provider numerical audit](IoT_Provider_Audit_v11.zip) • 23 December 2026

Extract separately and run **python -B verify.py** with CPython 3.12. This adds transfer across 14 service families, registry-only catalogs, matched omission controls and refitted exclusion tests. It also checks sensitivity to tie order and threshold fitting on the earlier panel. Both panels use TAPIR [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See the enclosed codebook for attribution, transformations and limitations. The two panels reuse the same source release.

SHA-256 **b5512c32cdc817e21433a717ee69a7a1958021be994713046f1dfb30e363a972**

## Recorded automations and physical sensors · Version 10

[Download the external numerical audit](IoT_External_Audit_v10.zip) · 23 December 2026

Extract this ZIP into its own directory and run `python -B verify.py` with CPython 3.12. No network connection is needed. The two panels start from archived candidate scores and sensor block counts. See the enclosed source notices for licences and the codebook for the missing-reference rules. This archive adds to the earlier audit below. Both can be verified separately. No private manuscript, original automation text or device credentials are included.

SHA-256 `0762791bcc4554184256e551128cb4c9668c2ed85704fa00f05843f1f5d845cd`

## Inspection, MASSIVE and water panels · Version 9

[Download the numerical audit](IoT_Numerical_Audit_v9.zip) · Version 9 · 23 December 2026

This archive contains numerical inputs, derived tables, source notices and offline verification scripts. It checks whether an agent proposes a different permitted operation after the target disappears and how scoring time and observation age affect a simulated approval.

## Run the audit

1. Download the ZIP using the link above and GitHub’s **Download raw file** control. The ZIP preserves paths and original line endings.
2. Extract it into a fresh folder. The top level contains `verify.py`, `SHA256SUMS`, `README.md` and three subdirectories.
3. From that folder use CPython 3.12 with assertions enabled.

```sh
python -B verify.py
```

The script uses the standard library and runs offline. It checks the 36 payload digests and independently recomputes the three panels. The ZIP is 1,543,512 bytes with SHA-256 `e9dd1d3d3f3d4f926154ec1b6a7ddbc48e1e4c6fc5703eddcdb44befc7860c14`.

| Folder | What the scripts check |
|---|---|
| audit | Two executions of the same 128 inspection pairs, stage clocks, 13 cutoff conflicts, 60,639 trace assignments and asset omissions |
| rates | Matched negative proposal rates, score thresholds and stratified paired intervals from 1,198 coded MASSIVE examples |
| water | Fixed and measured scoring times, shared encoder passes, counterfactual service replay and asset-level sensitivity |

The starting points are frozen scores, recorded durations and specified labels. Reproducing these computations cannot establish label validity, independently measure the original machine or demonstrate device safety. The water service is simulated. No participant records, device payloads, original language utterances or model weights are included.

## Data provenance

The archive includes attribution and transformation details. Aggregated delay pairs and indexed delays derive from [Lapland University of Applied Sciences](https://doi.org/10.5281/zenodo.18150618) and the [Jitterbug example](https://github.com/estcarisimo/jitterbug). The original Jitterbug MIT notice is preserved as supplied in the source. The language panel uses remapped categories and derived scores from [Amazon MASSIVE](https://huggingface.co/datasets/AmazonScience/massive), copyright Amazon.com Inc. or its affiliates. The Lapland and MASSIVE sources use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Consult each folder’s documentation for changes and source-specific terms.
