# Matching

<!-- agent-hint
covers: the match rule, example utterances, the result of a match, the order in the transformer chain, limits
source: ovos_utterance_plugin_cancel/__init__.py, ovos_utterance_plugin_cancel/locale/en-US/
generated: no
verify: python3 docs/check_examples.py
see: languages.md, python.md
-->

This page tells you which utterances the plugin drops and what occurs next.

## The rule

The speech-to-text stage can give more than one candidate text for one utterance.
The plugin tests each candidate against two lists of the selected language.

- `cancel.voc` holds the cancel phrases.
- `cancel.blacklist` holds veto openings, such as "spell" or "what is".

```mermaid
flowchart TD
    A[candidate utterance] --> B{starts with a veto opening?}
    B -- yes --> C[skip this candidate]
    B -- no --> D{ends with a cancel phrase?}
    D -- yes --> E[drop all candidates]
    D -- no --> C
```

When one candidate matches, the plugin drops the full list.
A veto applies only to the candidate that starts with the veto opening.
When no candidate matches, the plugin returns the list without a change.

## Examples

The table shows the result of this plugin alone.

| Language | Utterance | Result |
| :--- | :--- | :--- |
| `en-US` | `can you tell me the...ummm...oh, nevermind that` | dropped |
| `en-US` | `hello world cancel command` | dropped |
| `en-US` | `cancel that alarm please` | passes |
| `en-US` | `spell nevermind that` | passes |
| `en-US` | `what is the weather, cancel that` | passes |
| `en-US` | `reading list, cancel that` | passes |
| `en-US` | `CANCEL THAT` | passes |
| `en-US` | `cancel that.` | passes |

"cancel that alarm please" passes because the phrase is not at the end.
"spell nevermind that" passes because it starts with the veto opening "spell".
"reading list, cancel that" passes because it starts with the characters of the veto opening "read".

## How the text is compared

The plugin compares the characters of the text as they are.

- A capital letter in the text does not match a small letter in the list.
- A final period stops the match. With its default settings, the normalizer removes the punctuation at the end of the text. When it runs before this plugin, "cancel that." is dropped. See [Position in the chain](#position-in-the-chain).
- A veto opening also matches a longer first word, such as "saying" for "say".
- The `de-DE` phrase "vergiss Befehl" matches only text with the same capital letter.

## The result of a match

`transform()` returns an empty list and these context keys.

| Context key | Value |
| :--- | :--- |
| `canceled` | `True` |
| `cancel_reason` | `'stop_word'` |
| `cancel_word` | the phrase that matched |

`ovos-core` reads `canceled` and does not match an intent.
It sends these bus messages.

| Message | Data |
| :--- | :--- |
| `mycroft.audio.play_sound` | `uri`: the cancel sound |
| `ovos.utterance.cancelled` | with `ovos-core` 2.5.10a1 and later: `cancel_reason` and `cancel_by` |
| `ovos.utterance.handled` | marks the end of the utterance |

The cancel sound is the value of `cancel` in the `sounds` section of `mycroft.conf`.
Without that key, `ovos-core` asks for `snd/cancel.mp3`.
`ovos-audio` does not include that file, so a default install plays no sound.
To hear a sound, set `cancel` in the `sounds` section to the path of an audio file.

`cancel_by` is `ovos-utterance-cancel`, the name of the plugin object.
This name is different from the entry point name that you put in `mycroft.conf`.

## Position in the chain

The plugin has priority 15.
The [normalizer](https://github.com/OpenVoiceOS/ovos-utterance-normalizer) and the [corrections plugin](https://github.com/OpenVoiceOS/ovos-utterance-corrections-plugin) have priority 1.
The order of the three depends on the `ovos-core` release.

| `ovos-core` | Order | Text that this plugin tests |
| :--- | :--- | :--- |
| 2.5.5a2 and later | the lowest priority number runs first | the output of the normalizer and the corrections plugin |
| 2.5.5a1 and earlier, 2.1.1 included | the highest priority number runs first | the text before these two plugins change it |

With `ovos-core` 2.5.5a2 and later, an `order` list in the section replaces the priority order.
A plugin that is not in the list does not run.

```json
{
  "utterance_transformers": {
    "order": ["ovos-utterance-cancel-plugin", "ovos-utterance-normalizer"],
    "ovos-utterance-cancel-plugin": {},
    "ovos-utterance-normalizer": {}
  }
}
```

## Limits

The plugin compares only the start and the end of the text.
It does not know what the sentence means.

- A request that only mentions a cancel phrase can be dropped. See [issue 7](https://github.com/OpenVoiceOS/ovos-utterance-plugin-cancel/issues/7).
- The Dutch, Italian and Portuguese lists hold single verbs, so a request that ends with one is dropped. See [issue 58](https://github.com/OpenVoiceOS/ovos-utterance-plugin-cancel/issues/58).
- Some cancel phrases do not cancel, and some requests are dropped. See [issue 60](https://github.com/OpenVoiceOS/ovos-utterance-plugin-cancel/issues/60).
- A true cancel request that starts with a veto opening is not dropped, such as "what is the weather, cancel that".

---

[← Prev](index.md) · [Home](index.md) · [Next →](languages.md)
