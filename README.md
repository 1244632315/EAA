# EAA Minimal Release

This release folder contains the smallest runnable demo package for EAA.

## EAA At A Glance

Extract Anything for Astronomy (EAA) adapts the Segment Anything Model (SAM) into a general-purpose astronomical source extraction framework. The method targets the domain gap between natural images and astronomical data through domain-aware input reprojection and full finetuning of the feature encoder, then supports both interactive extraction and automatic extraction within one unified system.

![EAA concept figure](figs/eaa.png)

The summary below highlights the intended scope of the framework, its reported strengths, and the two demo workflows included in this release.

- EAA is designed as a unified source extraction framework instead of a method tied to a single instrument, band, or imaging condition.
- The framework combines two complementary workflows: point-prompt interactive extraction and full-image automatic instance extraction.
- The target use case is broad cross-band generalization, including ultraviolet, visible-light, radio, and millimeter-wave data.
- Reported strengths include improved deblending, stronger perceptual extraction behavior, and robust extraction across representative observing conditions.

The following figures provide a quick visual overview of the framework behavior. The comparison highlights how EAA differs from classical astronomical pipelines and Morpheus, while the example extractions illustrate the point-prompt and automatic extraction workflows used in the demo notebook.

### Comparison with Classical Methods

The figure below shows a qualitative comparison between classical astronomical pipelines, Morpheus, and the proposed EAA framework. EAA is intended to provide cleaner instance-level extraction, stronger deblending, and more perceptually coherent source boundaries across diverse astronomical scenes.

![Qualitative comparison between classical astronomical pipelines, Morpheus, and EAA](figs/comparison.jpg)

### Example Extractions

The following qualitative examples are copied from the notebook outputs and also stored in `figs/` for direct display in this README.

#### Point-Prompt Extraction

![Point-prompt extraction result](figs/04700_189.033304_62.173834_point_prompt.png)

#### Automatic Instance Extraction

![Automatic instance extraction result](figs/04700_189.033304_62.173834_automatic_instances.png)


## What Is Included

- `eaa_minimal_demo.ipynb`: the only notebook you need for the release demo
- `eaa_demo_utils.py`: local helper functions used by the notebook
- `weights/`: target directory for the downloadable EAA checkpoint
- `data/sample_images/*.tif`: four default RGB sample patches
- `figs/eaa.png`: the EAA concept figure
- `figs/*_point_prompt.png` and `figs/*_automatic_instances.png`: example extraction results copied from `outputs/`
- `figs/comparison.jpg`: qualitative comparison between classical astronomical pipelines, Morpheus, and EAA
- `figs/goodsn.png`: GOODS-N instance-level extraction data product example
- `vendor/micro_sam` and `vendor/torch_em`: local source copies required by the notebook
- `outputs/`: generated preview figures from the default sample images

## Checkpoint Download

Download the EAA checkpoint from Google Drive:

- [latest.pt](https://drive.google.com/file/d/1Ey3IhSaNwzhImPOF0TsRE1TW4bepaJSo/view?usp=drive_link)

Then place it at:

```text
weights/latest.pt
```

## Demo Data

The notebook uses four default RGB galaxy cutouts copied into:

```text
data/sample_images
```

Each image is a `513 x 513` centered target patch, so the point-prompt extraction demo uses the image center by default. The default files are:

- `00284_189.201700_62.109167.tif`
- `00912_189.134955_62.126149.tif`
- `04700_189.033304_62.173834.tif`
- `15936_189.116165_62.246970.tif`

You can replace them with any other RGB patch files by copying them into `data/sample_images` and editing `SAMPLE_NAMES` in the notebook.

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

## Data Products

The demo README includes one instance-level extraction data product example from the GOODS-N field.

### GOODS-N Example

![GOODS-N instance-level extraction data product](figs/goodsn.png)

## Citation

This work has been accepted by *The Astrophysical Journal Supplement Series (ApJS)* and is forthcoming.

Reference:

Wang, H., Zhang, T., Chen, S., Zhang, G., Shen, Z., Yang, X., Wheatley, P. J., Fernández Fernández, J., Apergis, I., Burleigh, M. R., Pollacco, D., Lin, B., Blake, J. A., & Zhang, X.  
*EAA: Adapting the Segment Anything Model for Perception-Driven Astronomical Source Extraction*.  
Accepted for publication in *The Astrophysical Journal Supplement Series (ApJS)*.
