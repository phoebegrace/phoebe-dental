# Phoebe Dental Studio

A concept website for a dental clinic in San Jose de Buenavista, Antique. It is a design mock-up, not a real clinic.

What you can do on the page:
- pop the bubbles around the floating tooth
- pick a treatment to see its time, price and steps
- compare crowded and aligned teeth in the smile studio, slide the whitening shade and try a clear aligner on
- tour the treatment room by touching the dots
- run the two-minute brushing timer
- add up an estimate and spread it over months
- book a visit in four steps and copy the summary

## Run it
Serve the `docs` folder with any web server, for example `python3 -m http.server -d docs`, and open the address it prints.

## Change it
- `docs/app.js` holds every word, price and time at the top of each part, and the page's motion (GSAP and ScrollTrigger, kept in `docs/vendor/`).
- `docs/style.css` holds the look.
- `render/` holds the scripts that made the pictures with Blender's Cycles engine (`pip install bpy`): `hero.py` (the tooth and bubbles), `teeth.py` (the teeth model), `clinic.py` (the room). `render/queue.sh` renders them into `raw/`, and `python3 render/assets.py raw docs` turns them into the site's pictures.

Prices, hours, the phone number and appointment times are samples. The pictures are computer renderings.

## Live preview

Once GitHub Pages is turned on for this repository (Settings, Pages, deploy from the `main` branch and the `/docs` folder), the site is served at https://phoebegrace.github.io/phoebe-dental/
