# Media Safe Area Audit

Find titles and logos that sit too close to the edge of a video frame, and how far to move them.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

On a phone, buttons and names cover the edges of a Short or a Reel. On a TV, the edges can be cut off. List where your titles, captions and logos sit, and this tells you which ones are too close to the edge, on which side, and by how many pixels.

    python tool.py example.json

```json
{
  "passed": false,
  "checked": 3,
  "outside": [
    {
      "name": "caption",
      "over_by": {
        "bottom": 50
      },
      "fits_if_moved": true
    },
    {
      "name": "logo",
      "over_by": {
        "right": 60
      },
      "fits_if_moved": true
    }
  ]
}
```

## The file

```json
{
  "width": 1080,
  "height": 1920,
  "margins": {
    "left": 60,
    "right": 120,
    "top": 220,
    "bottom": 420
  },
  "boxes": {
    "title": [80, 260, 860, 180],
    "caption": [90, 1420, 840, 130],
    "logo": [900, 240, 120, 120]
  }
}
```

- Each box is `[x, y, width, height]` in pixels, from the top left corner.
- `margins` are the edges you want to keep free. Leave them out to check only against the frame itself.

`fits_if_moved` is false when the box is larger than the safe area, so moving it will not help.

The margins in the example are only an example. Each app covers different parts of the screen and changes them now and then, so measure the app you publish to.

## Limits

It checks the numbers you give it. It does not look inside a video.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#media #python #opensource #unlimitedbdlabs #automation #observability
