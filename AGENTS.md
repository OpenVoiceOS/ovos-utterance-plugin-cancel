# AGENTS.md

An OpenVoiceOS utterance transformer plugin.
It drops an utterance that ends with a cancel phrase.

## Map

| Path | Holds |
| :--- | :--- |
| `ovos_utterance_plugin_cancel/__init__.py` | `NevermindPlugin`, the full plugin |
| `ovos_utterance_plugin_cancel/locale/<lang>/` | `cancel.voc` (phrases), `cancel.blacklist` (veto openings), `cancel.intent` (comments only) |
| `ovos_utterance_plugin_cancel/version.py` | version block that the release workflows write |
| `pyproject.toml` | dependencies and the `opm.transformer.text` entry point |
| `test/unittests/` | plugin behaviour and locale template syntax |
| `test/end2end/` | `ovoscope` tests of the bus messages |
| `docs/` | user documentation and `check_examples.py` |

## Test and lint

Unit tests, as in `.github/workflows/build-tests.yml` and `coverage.yml`:

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[dev]"
.venv/bin/pytest test/unittests
```

End-to-end tests, as in `.github/workflows/ovoscope.yml`:

```bash
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test/end2end
```

Lint, as in `.github/workflows/lint.yml` (ruff): `ruff check .`

Docs: `python3 docs/check_examples.py`

## Rules

- Each line of a `.voc` or `.intent` file that is not a comment must expand (`test/unittests/test_locale_templates.py`).
- Each locale that `test_all_locales_have_cancel_words` lists must load cancel phrases (`test/unittests/test_plugin.py`).
- The default name is `ovos-utterance-cancel` and the default priority is 15 (`test_plugin_name_and_priority`).
- A match returns `canceled`, `cancel_reason` and `cancel_word` (`test_cancel_context_carries_both_key_forms`).
- Keep the `START_VERSION_BLOCK` and `END_VERSION_BLOCK` markers in `version.py`. Do not edit the version.
- The entry point name `ovos-utterance-cancel-plugin` is the key in `mycroft.conf`. A change breaks each configuration.
