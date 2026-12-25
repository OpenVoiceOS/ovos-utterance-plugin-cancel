# Python API

<!-- agent-hint
covers: the NevermindPlugin class, its methods, the context keys it reads
source: ovos_utterance_plugin_cancel/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: matching.md, languages.md
-->

This page is for code that calls the plugin without `ovos-core`.

## The class

`ovos_utterance_plugin_cancel.NevermindPlugin` is a subclass of the `UtteranceTransformer` class of `ovos-plugin-manager`.

| Signature | Returns |
| :--- | :--- |
| `NevermindPlugin(name="ovos-utterance-cancel", priority=15)` | the plugin object |
| `transform(utterances, context=None)` | a tuple: the list of utterances and a dict of context keys |
| `get_cancel_words(lang="en-US")` | the expanded cancel phrases of the language, in no fixed order |
| `get_cancel_blacklist(lang="en-US")` | the expanded veto openings of the language, in no fixed order |

Both `get_` methods return an empty list when the language has no file.
The object keeps the result of each language tag in memory.

## The context

`transform()` reads the language from `context["lang"]`, then from `context["session"]["lang"]`.

```python
from ovos_utterance_plugin_cancel import NevermindPlugin

plugin = NevermindPlugin()
utterances, extra = plugin.transform(["não importa"], {"session": {"lang": "pt-PT"}})
```

After this call, `utterances` is an empty list and `extra["cancel_word"]` is the phrase that matched.
[Matching](matching.md#the-result-of-a-match) lists all the returned keys.

---

[← Prev](languages.md) · [Home](index.md)
