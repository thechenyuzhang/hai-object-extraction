# When do two objects become one crop?

Two black rectangles on a white background look like an easy segmentation task. Move the rectangles close enough together and even a clearly visible white gap can disappear from the mask.

I built this Python tool as a research assistant at Stanford HAI. The analysis needed individual objects from photographs, so I separated the choice of foreground detector from the code that labels regions and saves crops. That division made it possible to isolate a failure before changing any model.

## A failure you can reproduce with two rectangles

The [regression test](test_threshold.py) draws two 25 × 30 rectangles on a 120 × 70 canvas. The comparison below varies only the second rectangle's position and counts the connected regions in the threshold mask. The minimum area stayed at 300 pixels.

| Gap in the input | Foreground regions after processing | Crop dimensions |
|---|---|---|
| 40 white columns | Two regions of 750 pixels each | Two at 25 × 30 |
| 1 white column | One region of 1,530 pixels | One at 51 × 30 |
| Touching | One region of 1,500 pixels | One at 50 × 30 |

The [threshold implementation](extract_objects.py) applies Otsu's method, a 3 × 3 opening and a 5 × 5 closing. The closing fills the one-column gap. The merged region includes **30 pixels that started out white**. Raising the area cutoff cannot split it. The cropper uses the region's bounding box on the working image, so the white stripe can still be visible in the resulting PNG.

## Choose the detector by its failure mode

| Mask strategy | A useful first case | Inspect when it fails |
|---|---|---|
| `threshold` | Dark objects on a light background | Background and object intensities overlap |
| `color` | Objects with distinct colors | Color varies across one object |
| `edge` | Strong outlines | Broken edges or joined outlines |
| `background_removal` | A photograph with a complex background | The model removes part of the foreground |

For a photograph, hold the input and minimum area fixed, write each method to a fresh directory and count missed, joined and fragmented objects separately. The [worked examples](example_usage.py) and [saved crops](objects) show how the files are organized. Comparing methods across photographs would take a held-out set with agreed object boundaries.

<details>
<summary>Run the two-crop test and inspect the one-pixel gap in memory</summary>

Create a Python environment and install Pillow, NumPy, SciPy and scikit-image for the threshold example. The full [requirements](requirements.txt) also cover the optional background model.

```sh
python3 -m unittest test_threshold
python3 extract_objects.py images/test1.JPG --method threshold --min_area 300 --out_dir scratch/threshold
```

The threshold path runs without loading the background model. To reproduce the table without writing crops, use the two x-coordinates from the test, then bring the second rectangle closer.

```sh
python3 - <<'PY'
from PIL import Image, ImageDraw
from skimage.measure import label, regionprops
from extract_objects import create_mask

for second in (75, 36, 35):
    image = Image.new("RGB", (120, 70), "white")
    draw = ImageDraw.Draw(image)
    for x in (10, second):
        draw.rectangle((x, 15, x + 24, 44), fill="black")
    mask = create_mask(image, "threshold")
    regions = regionprops(label(mask, connectivity=2))
    print(second - 35, [int(r.area) for r in regions if r.area >= 300])
PY
```

</details>

[Extraction parameters (archive)](https://github.com/thechenyuzhang/hai-object-extraction/blob/e8109a34b0882f563ef4b807f3ed4c8b497f7890/README.md)
