# solodrill-decks

Flashcard decks for SoloDrill, a terminal spaced-repetition tool. The decks are plain markdown, so they are readable without it. Each deck here comes from a source whose license allows derived works to be shared.

## Decks

| Deck | Cards | Source | License |
|---|---|---|---|
| [The Rust Programming Language](decks/the-rust-programming-language/README.md) | 403 | [The Rust Programming Language](https://doc.rust-lang.org/book/) (online book) | MIT |

## Install a deck

```
solodrill import https://mattpsullivan.github.io/solodrill-decks/the-rust-programming-language.zip
```

The zip's file name becomes the course name. Importing the same zip again updates the cards and keeps your review history.

## Layout

- `decks/<name>/`: one folder per deck. Chapter files in bookcards markdown, a README and a LICENSE.
- `docs/<name>.zip`: the published zip, served by GitHub Pages.
- `scripts/make_zips.py`: rebuilds every zip from `decks/`. Run it after editing a deck and commit the result.

A deck's folder name must not change after it is published. Card ids include the course name, so a rename resets review history for everyone who imported it.

## Licenses

Each deck carries its own LICENSE and attribution notice, and both travel inside the zip. These decks are unofficial study aids. They are not affiliated with or endorsed by the authors or publishers of the source material.
