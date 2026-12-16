"""Exercise the non-neural extraction path with a generated, two-object fixture."""
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw
from extract_objects import create_mask, extract_and_save_objects


class ThresholdTest(unittest.TestCase):
    def test_two_crops(self):
        image = Image.new("RGB", (120, 70), "white")
        draw = ImageDraw.Draw(image)
        for x in (10, 75):
            draw.rectangle((x, 15, x + 24, 44), fill="black")
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            extract_and_save_objects(image, create_mask(image, "threshold"), out, 300)
            files = sorted(out.glob("*.png"))
            self.assertEqual(len(files), 2)
            for file in files:
                with Image.open(file) as crop:
                    self.assertEqual(crop.size, (25, 30))


if __name__ == "__main__":
    unittest.main()
