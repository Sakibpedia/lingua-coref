# lingua-coref

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Heuristic pronoun resolution using gender agreement and recency.

Part of [**Lingua Lab**](https://github.com/Sakibpedia/lingua-lab) — a family of small,
dependency-free analytical-linguistics libraries by [S M Nazmuz Sakib](https://github.com/Sakibpedia).

## Install

```bash
pip install -e .
```

No runtime dependencies — standard library only.

## Usage

```python
from lingua_coref import resolve

print(resolve("Alice went home. She was tired."))
```

## Design notes

Third-person pronouns are linked to the nearest preceding compatible antecedent. Capitalized tokens and nouns following articles are considered candidate antecedents.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

4 tests included.

## License

MIT © S M Nazmuz Sakib (2026).
