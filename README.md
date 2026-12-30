# FORMULA 1 QUIZ

A responsive, single-page Formula 1 quiz with driver selection, six question sets, race intro videos, shuffled answers, score tracking, and a personalized result screen.

## Features

- Premium F1-inspired visual design with animated page transitions, red slashes, layered race photography, responsive layouts, and Titillium Web typography.
- One fixed, full-screen `f1intro.mp4` video continues behind every page. A shared overlay keeps quiz text readable; a red-and-black animated fallback appears if the video is unavailable.
- Centered transparent `logo-transparent.png` with red glow, tagline, animated diagonal lines, question stats, and a fixed SOUND ON / SOUND OFF button visible on every page. Sound starts muted and the first click enables it.
- 22-driver carousel with team, number, dialogue, arrows, clickable side drivers, swipe support, and a selection counter. The selected driver is remembered in local storage.
- Six photographic set cards, each with 15 questions (90 total), exact question images, shuffled options, answer feedback, animated progress, and scoring.
- Full-screen `lightsout.mp4` before each selected set, with sound, a top-right skip control, and automatic continuation if playback errors or does not start within three seconds. The background video stays playing but is muted during the lights-out clip; its sound preference is restored afterward.
- Video failures are reported with `console.warn`; the quiz continues or displays an animated fallback instead of an on-screen error box or black screen.
- Driver result cut-outs, score and percentage, achievement message, and working replay / set / driver actions.
- Confetti on results of 10 or more.
- Responsive layouts and keyboard-visible focus styles.

## Run

Open `index.html` with VS Code Live Server. The exact video files are `f1intro.mp4` (continuous background) and `lightsout.mp4` (set transition); both are MP4 files and must remain beside `index.html`. Live Server is recommended because browsers may block video playback from a `file://` URL. If playback fails, the page logs the reason in the console and safely continues. Internet access is needed to load Titillium Web from Google Fonts; system fonts are used if it is unavailable.

## Folder structure

Keep all these files alongside `index.html`:

```text
index.html
README.md
make_cutouts.py
logo.jpeg          logo-transparent.png
albon.png       alonso.png      arvid.png        bearman.png
bottas.png      camara.png      franco.png       gabi.png
gasly.png       hadjar.png      kimi.png         leclerc.png
lewis.png       liam.png        max.png          nico.png
norris.png      oscar.png       perez.png        russell.png
sainz.png       stroll.png
aston.jpg       austin.png      baku.png         clark.jpg
f2004.jpg       fangio.jpg      ferrari.jpg      lauda.jpg
lotus79.jpg     mclaren.jpg     mercedes.jpg     monaco.png
redbull.jpg     schumacher.jpg  senna.jpg
silverstone.png spa.png         suzuka.png       tyrrell.jpg
w11.jpg         williams.jpg
f1intro.mp4     lightsout.mp4
*-cutout.png
```

`make_cutouts.py` generates `*-cutout.png` files for the 22 driver portraits. All pictures and videos must stay in the same folder as `index.html`; the page uses these exact filenames.

## Question sets and editing questions

There are six sets of 15 questions: Easy Set 1, Easy Set 2, Medium Set 1, Medium Set 2, Hard Set 1, and Hard Set 2. The question data is in the `questionSets` array in `index.html`. Each entry is:

```js
["Question text", ["Option A", "Option B", "Option C", "Option D"], "B", "max"]
```

The third value is the correct answer letter (`A` through `D`). The last value is the question image key, or `null` for no image. Existing image keys and their exact filenames are in `imageFiles`. To add a question, add one entry to a set and keep the set at 15 questions if you want its counter, progress, and result denominator to remain 15. To use an image, add its exact existing filename to `imageFiles` and use the matching key as the last value.

## Changing a driver picture

Replace the matching driver's `.png` picture in this folder while keeping its filename (for example, `max.png`). The carousel and selection chip use that file. For the result page, regenerate its `max-cutout.png` using `python make_cutouts.py`; if a cut-out is absent, the page automatically uses the original picture.
