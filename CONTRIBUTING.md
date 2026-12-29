# Contributing

You don't need to know how to program.

## Correct a sentence

1. Open the guide's text in your language, for example [`guides/garmin-vivoactive-5/content/en.md`](guides/garmin-vivoactive-5/content/en.md).
2. Press the pencil.
3. Change the sentence. Leave the lines with `id` as they are.
4. Press **Commit changes** and say in a few words what you changed.

If you don't own the repository, GitHub sends your change as a suggestion, and the owner approves it.

## Tell us something is confusing

[Open an issue](../../issues/new/choose). “I got lost here” is a useful report.

## Translate a guide

Copy `content/en.md`, name it with the language code (`de.md`, `pt.md`), and translate everything except the `id` lines. Use the menu names from the maker's manual in that language, because they have to match the product. The watch guide also keeps its button labels and the words on the watch inside `index.html`, so a new language there needs those too.

## Before you send it

- Run `python tools/check.py`.
- Check facts against the official manual.
- Read [Writing for everyone](docs/writing-for-everyone.md).
