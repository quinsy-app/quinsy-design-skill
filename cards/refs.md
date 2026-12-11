# Card: refs (references)
1. Ask once: 3-5 images of how it should FEEL (two of them NOT websites or apps like this one), 1-2 of how it must
   NOT look, and any brand assets (locked).
2. Videos: `python3 tools/video_frames.py design/refs/frames <videos>`. Tall screenshots: `python3 tools/crop_tall.py design/refs/crops <refs> --quadrants`.
3. `python3 tools/measure_refs.py design/refs/*.png > design/refs/measure.json`.
4. Per image `design/refs/<n>-read.md`, first two lines `role: feel|anti` and `category: own|other`, then the read
   (method/board-read.md).
5. `design/refs/category-default.md`: 30+ words on what a typical page of this category looks like. This is the page
   to beat.
No images: `design/refs/mood.md` (method/intake.md).
