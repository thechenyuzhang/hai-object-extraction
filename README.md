# From photos to individual object crops

A photograph contains several objects, but the next step in an analysis expects one image per object. This Python pipeline creates a foreground mask, labels connected regions and writes a separate crop for every region large enough to keep.

I built the tool as a research assistant at Stanford HAI. The common crop stage made it possible to change the segmentation method without having to rewrite downstream image handling. The threshold path also works without loading the background-removal model.

## Where a missing crop can come from

| Mask strategy | A useful first case | Inspect when it fails |
|---|---|---|
| `threshold` | Dark objects on a light background | Background and object intensities overlap |
| `color` | Objects with distinct colors | Color varies across one object |
| `edge` | Strong outlines | Broken edges or joined outlines |
| `background_removal` | A photograph with a complex background | The model removes part of the foreground |

A connected mask can join two touching objects. Increasing the area cutoff will never separate them. Conversely, a good mask can lose a small object at the filtering stage. For a controlled comparison, keep the input and minimum area fixed and use a fresh output directory per method.

## Try the threshold path

Create a Python environment and install Pillow, NumPy, SciPy and scikit-image for the threshold example. The full [requirements](requirements.txt) also cover the optional background model.

```sh
python3 -m unittest test_threshold
python3 extract_objects.py images/test1.JPG --method threshold --min_area 300 --out_dir scratch/threshold
```

The [test](test_threshold.py) draws two 25 × 30 rectangles on a 120 × 70 canvas. Each contains 750 pixels, comfortably above the 300-pixel cutoff. The observed result was two PNG files, each 25 × 30. That makes a useful regression check for both separation and bounding-box dimensions.

## Inspect a real image

Follow [mask creation and cropping](extract_objects.py), compare the [method examples](example_usage.py) and examine the [saved crops](objects). Count missed, merged and fragmented objects separately. Crops from a previous run can make a new method look more productive than it is.

The rectangles test checks a controlled scene. To compare methods on photographs, first mark the intended objects on a held-out set and score all four methods against that same set.

[Extraction parameters (archive)](https://github.com/thechenyuzhang/hai-object-extraction/blob/e8109a34b0882f563ef4b807f3ed4c8b497f7890/README.md)
