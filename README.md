# EAA Minimal Release

This release folder contains the smallest runnable demo package for EAA.

## EAA At A Glance

Extract Anything for Astronomy (EAA) adapts the Segment Anything Model (SAM) into a general-purpose astronomical source extraction framework. The method targets the domain gap between natural images and astronomical data through domain-aware input reprojection and full finetuning of the feature encoder, then supports both interactive extraction and automatic extraction within one unified system.

![EAA concept figure](figs/eaa.png)

## Key Points From The Paper

- EAA is designed as a unified source extraction framework instead of a method tied to a single instrument, band, or imaging condition.
- The framework combines two complementary workflows: point-prompt interactive extraction and full-image automatic instance extraction.
- The target use case is broad cross-band generalization, including ultraviolet, visible-light, radio, and millimeter-wave data.
- Reported strengths include improved deblending, stronger perceptual extraction behavior, and robust extraction across representative observing conditions.
- On CANDELS, the paper reports nearly `80%` completeness for sources with `H < 27 AB`.
- On GALEX ultraviolet data, the paper reports more than `95%` completeness for sources with `NUV < 21`.
- On ground-based visible-light observations, the paper reports more than `90%` completeness for sources with `Gaia-G < 12`.
- On FIRST radio data, the paper reports more than `95%` completeness for sources with `FPEAK > 5`.
- Compared with SExtractor, Morpheus, and vanilla SAM, EAA emphasizes broader functionality together with stronger deblending and perceptual extraction capability.
- The main limitation highlighted in the abstract is lower faint-source detection sensitivity than SExtractor.


## What Is Included

- `eaa_minimal_demo.ipynb`: the only notebook you need for the release demo
- `eaa_demo_utils.py`: local helper functions used by the notebook
- `weights/latest.pt`: the runnable checkpoint used by the demo
- `data/sample_images/*.tif`: four default RGB sample patches
- `figs/eaa.png`: the EAA concept figure
- `figs/*_point_prompt.png` and `figs/*_automatic_instances.png`: example extraction results copied from `outputs/`
- `figs/comparison.jpg`: qualitative comparison between classical astronomical pipelines, Morpheus, and EAA
- `figs/cosmos.png`, `figs/egs.png`, `figs/goodsn.png`, `figs/uds.png`, and `figs/goodss.png`: instance-level extraction data products for five survey fields
- `vendor/micro_sam` and `vendor/torch_em`: local source copies required by the notebook
- `outputs/`: generated preview figures from the default sample images

## Default Checkpoint

The notebook uses the local checkpoint:

```text
weights/latest.pt
```

## Default Demo Data

The notebook uses RGB galaxy cutouts copied into:

```text
data/sample_images
```

Each image is a `513 x 513` centered target patch, so the point-prompt extraction demo uses the image center by default.

## What The Notebook Demonstrates

1. Loading the finetuned EAA checkpoint.
2. Running point-prompt extraction with one positive point at the image center.
3. Running automatic instance extraction on the same image.
4. Extracting the center instance from the automatic instance map.
5. Saving qualitative preview figures to `outputs/`.

## Run

Open Jupyter with the `sam_test` environment and run:

```text
eaa_minimal_demo.ipynb
```

The notebook is designed to run on CPU or CUDA. It will choose CUDA automatically when available.
It prepends `vendor` to `sys.path`, so it uses the local bundled source code instead of importing from the repository root.

## Default Sample Images

The notebook starts from these four files:

- `00284_189.201700_62.109167.tif`
- `00912_189.134955_62.126149.tif`
- `04700_189.033304_62.173834.tif`
- `15936_189.116165_62.246970.tif`

You can replace them with any other RGB patch files by copying them into `data/sample_images` and editing `SAMPLE_NAMES` in the notebook.

## Qualitative Comparison

The figure below shows a qualitative comparison between classical astronomical pipelines, Morpheus, and the proposed EAA framework. EAA is intended to provide cleaner instance-level extraction, stronger deblending, and more perceptually coherent source boundaries across diverse astronomical scenes.

![Qualitative comparison between classical astronomical pipelines, Morpheus, and EAA](figs/comparison.jpg)

## Data Products

The `figs/` directory also includes instance-level extraction data products for five survey fields. These figures provide qualitative demonstrations of EAA automatic extraction on full astronomical scenes.

- `cosmos`: COSMOS field
- `egs`: EGS field
- `goodsn`: GOODS-N field
- `uds`: UDS field
- `goodss`: GOODS-S field

### COSMOS

![COSMOS instance-level extraction data product](figs/cosmos.png)

### EGS

![EGS instance-level extraction data product](figs/egs.png)

### GOODS-N

![GOODS-N instance-level extraction data product](figs/goodsn.png)

### UDS

![UDS instance-level extraction data product](figs/uds.png)

### GOODS-S

![GOODS-S instance-level extraction data product](figs/goodss.png)

## Example Extractions

The following qualitative examples are copied from the notebook outputs and also stored in `figs/` for direct display in this README.

### Point-Prompt Extraction

![Point-prompt extraction result](figs/04700_189.033304_62.173834_point_prompt.png)

### Automatic Instance Extraction

![Automatic instance extraction result](figs/04700_189.033304_62.173834_automatic_instances.png)

## Citation

This work has been accepted by *The Astrophysical Journal Supplement Series (ApJS)* and is forthcoming.

Reference:

Wang, H., Zhang, T., Chen, S., Zhang, G., Shen, Z., Yang, X., Wheatley, P. J., Fernández Fernández, J., Apergis, I., Burleigh, M. R., Pollacco, D., Lin, B., Blake, J. A., & Zhang, X.  
*EAA: Adapting the Segment Anything Model for Perception-Driven Astronomical Source Extraction*.  
Accepted for publication in *The Astrophysical Journal Supplement Series (ApJS)*.
