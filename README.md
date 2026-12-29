# The Future of Instructions

**Scan a QR code. Get instructions you can touch, read in your language, and help improve.**

**[Visit the site](https://carlospcharlie.github.io/the-future-of-instructions/)** · **[Try the watch guide](https://carlospcharlie.github.io/the-future-of-instructions/guides/garmin-vivoactive-5/)** · [Leer en español](README.es.md)

![The interactive watch guide: a 3D watch in a white circle, with practice buttons beside it](assets/guide-desktop.jpg)

## Why this exists

My father has a Garmin watch, and he had trouble understanding it. What do the calories mean? How do you change the watch face? What is the paid option, and does he need it?

The answers were in the manual. The manual was the problem. So I made him a guide he could touch, with large text and plain words. Then I thought: every product should come with one of these.

[Read the whole story](docs/story.md)

## The idea

1. **A QR code** on the box or the product, where the paper manual is today.
2. **A guide you use, not just read.** You practise on a copy of the product, where nothing can go wrong.
3. **Text anyone can improve.** Spot a mistake, correct it, and everyone who scans the code sees the better version.

A printed manual is finished the day it is printed. A code on the box can lead to a guide that keeps getting better.

## The first guide

**vívoactive 5 watch**, in Spanish, English, French and Italian: [`guides/garmin-vivoactive-5`](guides/garmin-vivoactive-5)

- A 3D watch to turn, tap and press
- Six step-by-step practices, each with a “Do it for me” button
- What every number means, in plain words
- Three text sizes, search, and read-aloud where the device has a voice

<img src="qr/garmin-vivoactive-5.svg" width="180" alt="QR code for the watch guide">

Scan it, or [open the guide here](https://carlospcharlie.github.io/the-future-of-instructions/guides/garmin-vivoactive-5/). See [QR codes](docs/qr-codes.md) before printing one.

## Change the text

All the explanations live in simple files, one per language: [`es.md`](guides/garmin-vivoactive-5/content/es.md), [`en.md`](guides/garmin-vivoactive-5/content/en.md), [`fr.md`](guides/garmin-vivoactive-5/content/fr.md), [`it.md`](guides/garmin-vivoactive-5/content/it.md). Open one, press the pencil, edit, save. No code needed.

## Make a guide for something else

Copy [`guides/_template`](guides/_template) and follow [Add a guide](docs/add-a-guide.md).

## Documents

| Document | What it covers |
|---|---|
| [Story](docs/story.md) | Where the idea came from |
| [Vision](docs/vision.md) | What instructions could become, and what is still unsolved |
| [Add a guide](docs/add-a-guide.md) | Making one for another product |
| [Writing for everyone](docs/writing-for-everyone.md) | Words, size and layout that work for older people |
| [QR codes](docs/qr-codes.md) | Making, printing and testing them |
| [Roadmap](docs/roadmap.md) | What is done and what comes next |
| [Contributing](CONTRIBUTING.md) | How to correct or translate a guide |

## Run it on your computer

```
python3 -m http.server
```

Then open <http://localhost:8000>. Opening the files directly will not work, because the page loads its text from separate files.

## Not official

This is an independent project. It is not made or approved by Garmin. Garmin, vívoactive, Body Battery, Garmin Pay and Connect IQ are trademarks of Garmin. The watch in the guide is an original drawing, not a copy of the product.
