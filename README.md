# ovos-utterance-plugin-cancel

[![PyPI](https://img.shields.io/pypi/v/ovos-utterance-plugin-cancel)](https://pypi.org/project/ovos-utterance-plugin-cancel/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

This is an [OpenVoiceOS](https://openvoiceos.org) utterance transformer plugin. It cancels an utterance when the user says a cancel or "nevermind" phrase at the end.

**Example:** for the phrase *"Hey Mycroft, can you tell me the weather in… ugh, nevermind that"*, the plugin drops the utterance, and no skill fires.

## Installation

```bash
pip install ovos-utterance-plugin-cancel
```

## How it works

The plugin runs before skill matching. It checks whether the end of the utterance matches any phrase from `locale/<lang>/cancel.intent`. On a match, it returns an empty utterance list with context `{"canceled": True, "cancel_reason": "stop_word", "cancel_word": "<phrase>"}`. `cancel_reason` is the OVOS-TRANSFORM-1 §8.1 key; `cancel_word` holds the matched phrase.

The plugin selects the language automatically with `langcodes.closest_match`. Phrases support bracket-expansion syntax, for example `cancel (it|that)`.

## Supported languages

`ca-ES` · `da-DK` · `de-DE` · `en-US` · `es-ES` · `fr-FR` · `gl-ES` · `it-IT` · `nl-NL` · `pt-BR` · `pt-PT`

To add a language, create `ovos_utterance_plugin_cancel/locale/<lang>/cancel.intent` with one phrase per line.

## Configuration

This plugin is **enabled by default** in `ovos-config` alongside the other standard utterance transformers:

```json
"utterance_transformers": {
    "ovos-utterance-normalizer": {},
    "ovos-utterance-plugin-cancel": {},
    "ovos-utterance-corrections-plugin": {}
}
```

To disable it, add `"enable": false` to your config:

```json
"utterance_transformers": {
    "ovos-utterance-plugin-cancel": {"enable": false}
}
```

## Development

```bash
git clone https://github.com/OpenVoiceOS/ovos-utterance-plugin-cancel
cd ovos-utterance-plugin-cancel
uv pip install -e ".[dev]"
uv run pytest test/ -v --cov=ovos_utterance_plugin_cancel
```

## Related projects

- [OpenVoiceOS/ovos-utterance-normalizer](https://github.com/OpenVoiceOS/ovos-utterance-normalizer): normalizes utterances before this plugin runs
- [OpenVoiceOS/ovos-utterance-corrections-plugin](https://github.com/OpenVoiceOS/ovos-utterance-corrections-plugin): corrects utterances after this plugin runs

## Credits

- [@penrods](https://github.com/MycroftAI/mycroft-core/pull/1274): original Mycroft PR
- [NeonGecko](https://github.com/NeonGeckoCom/neon-utterance-plugin-cancel): original plugin
