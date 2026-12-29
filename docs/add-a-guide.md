# Add a guide

You can make a useful guide without programming. A 3D model is a bonus, not a requirement.

## 1. Collect the real questions

Ask someone who uses the product, ideally someone who finds it hard:

- What do you use it for?
- What have you given up on?
- What are you afraid of pressing?

Those answers are your sections.

## 2. Copy the template

Copy the folder `guides/_template` and name the copy after the product, for example `guides/washing-machine`. Use small letters and hyphens. The name goes into the QR code, so **it can't change once the code is printed**.

## 3. Write the text

Edit `content/en.md`, and add one file per language. Each section looks like this:

```
## Steps

<!-- id: steps -->

> How much you've walked today

The watch counts your steps. Each day it suggests a **goal**.

1. First step.
2. Second step.

→ Settings › System › Display
```

- `##` is the title.
- The `id` line joins the same section across languages. Keep it the same in every file.
- `>` is the one-line summary shown before the section is opened.
- `→` with `›` between the names draws a menu path.
- `**bold**`, `1.` and `-` lists, and `[links](https://example.com)` also work. Nothing else does, on purpose.

Then list your languages at the top of the script in `index.html`.

## 4. Check it

```
python tools/check.py
```

This finds sections missing from a language.

## 5. Make the QR code

```
pip install segno
python tools/make_qr.py washing-machine
```

See [QR codes](qr-codes.md) before you print it.

## 6. Watch someone use it

Give it to one person and say nothing. Wherever they stop, the guide needs work.

## Rules for every guide

- Check facts against the maker's manual and link to it.
- Say clearly that the guide is not official.
- Don't copy the manual's text, logo or pictures.
- Put safety warnings first, and never shorten them until they lose their meaning.
