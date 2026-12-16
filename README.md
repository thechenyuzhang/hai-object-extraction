# From photos to individual object crops

Four mask strategies feed the same connected-component and crop stage. Comparing methods on a fixed image helps isolate whether errors come from segmentation or the minimum area threshold.

## How it works

Read [the extraction functions](extract_objects.py) in order from mask generation to `extract_and_save_objects`. The [examples](example_usage.py) cover alternative methods. Use a fresh output folder so a previous run cannot leave extra numbered crops.

After installing the image dependencies, try `python3 extract_objects.py images/test1.JPG --method threshold --out_dir scratch/threshold`. The [archived crops](objects) are examples. The threshold path now loads independently of the optional background-removal model.

## Offline check

```sh
python3 -m unittest test_threshold
```

## Results and limits

A generated image containing two black rectangles produced exactly two 25 by 30 pixel PNGs. This checks segmentation and file output on a controlled input. Accuracy on photographs remains unmeasured.

[Extraction parameters at the original revision](https://github.com/thechenyuzhang/hai-object-extraction/blob/e8109a34b0882f563ef4b807f3ed4c8b497f7890/README.md)
