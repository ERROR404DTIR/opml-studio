<div align="center">

<img src="assets/flow.svg" alt="opml-studio workflow" width="100%">

# opml-studio

**Validate, merge and deduplicate OPML subscription lists while keeping the original feed URLs intact.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

Validate, merge and deduplicate OPML subscription lists while keeping the original feed URLs intact. It is designed for local workflows: input stays on your machine, and output is easy to inspect or pass to another program.

## Features

- Validates OPML roots and reports missing or repeated feed URLs.
- Merges multiple lists while keeping the first occurrence of each feed URL.
- Writes a clean OPML 2.0 document with stable ordering.
- Never contacts feed servers or changes source files.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py merge subscriptions.opml work.opml personal.opml
```

Run `python3 main.py --help` for the complete command reference.

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 main.py --self-test
```

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Contributing

Include a small reproducible fixture with bug reports. Keep changes focused and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
