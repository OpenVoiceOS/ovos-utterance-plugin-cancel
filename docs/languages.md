# Languages

<!-- agent-hint
covers: how the plugin selects a language, the supported locales, how to change the phrases
source: ovos_utterance_plugin_cancel/locale/, ovos_utterance_plugin_cancel/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: matching.md, python.md
-->

This page lists the supported languages and tells you how the plugin selects one.

## Language selection

The plugin takes the language from the message context.
It reads `lang`, then `session.lang`, and uses `en-US` when both are empty.

`ovos-core` sets `lang` from the message before the transformers run.
The plugin does not read `stt_lang` or `detected_lang`.

The loader of `ovos-spec-tools` reads the directory with the same tag.
Without one, it reads the nearest directory within a language distance of 10.
When no directory is near enough, the plugin logs a warning and the utterance passes.

## Supported languages

| Language | Directory | Example cancel phrase | Example veto opening |
| :--- | :--- | :--- | :--- |
| `pt-PT` | `pt-PT` | `não importa` | `diz-me o` |
| `pt-BR` | `pt-BR` | `cancele isso` | `me diga o` |
| `es-CO` | `es-ES` | `olvídalo` | `dime el` |
| `fr-FR` | `fr-FR` | `oublier la commande` | `apprends-moi` |
| `it-IT` | `it-IT` | `lascia perdere il comando` | `insegnami` |
| `de-DE` | `de-DE` | `vergiss das` | `bring mir bei` |
| `nl-NL` | `nl-NL` | `laat maar zitten` | `leer me` |
| `da-DK` | `da-DK` | `glem det` | `lær mig` |
| `kab` | `kab` | `sefsex-it` | none |
| `hi-IN` | not supported | none | none |
| `bn-IN` | not supported | none | none |
| `mwr` | not supported | none | none |
| `ca-ES` | `ca-ES` | `oblida-ho` | `ensenya'm` |
| `en-US` | `en-US` | `nevermind that` | `teach me` |
| `es-ES` | `es-ES` | `olvídalo` | `enséñame` |
| `gl-ES` | `gl-ES` | `deixa estar` | `ensíname` |

There is no `es-CO` directory, so the plugin reads the `es-ES` phrases.
`kab` has no veto list.

To see all phrases of a language, read its `cancel.voc` and `cancel.blacklist` in
[`ovos_utterance_plugin_cancel/locale`](../ovos_utterance_plugin_cancel/locale).

## Change the phrases

Translations go through [OVOS Localize](https://github.com/OpenVoiceOS/ovos-localize).

The files use these rules.

- Each line is one phrase or one template.
- `(a|b)` gives the alternatives `a` and `b`. An empty alternative, as in `(den|)`, makes the word optional.
- A line that starts with `#` is a comment.

A new language needs a `cancel.voc` file in a directory with its language tag.
The `cancel.blacklist` file is optional.
The plugin does not read the `cancel.intent` files, which hold only comments.

---

[← Prev](matching.md) · [Home](index.md) · [Next →](python.md)
