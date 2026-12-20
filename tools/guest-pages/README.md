# Guest pages, Path Finders, series pages and Guest Bookshelf

Generated pages: `guests/`, `path-finder/`, `series/`, `episodes.html`, `bookshelf.html`.

To add or change a guest:
1. Edit the guest's entry in `guests_q1.py` to `guests_q4.py` (quotes must be word for word from the transcript).
2. `python3 tools/guest-pages/build_site.py .` (needs `pip install qrcode`)
3. `node tools/guest-pages/render_pdfs.js .` (needs Playwright) to make the 4x6 color and low-ink PDFs; it reports any card text that overflows.

`patch_home.py` was a one-time change to `index.html` and should not be run again.
For a new series, add it to `SERIES` in `site_data.py` and its episodes to `episodes.json`.
