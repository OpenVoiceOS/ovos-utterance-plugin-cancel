# ovos-utterance-plugin-cancel

<!-- agent-hint
covers: what the plugin does, install, configuration, one Python example
source: ovos_utterance_plugin_cancel/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

An [OpenVoiceOS](https://openvoiceos.org) utterance transformer plugin.
It drops a command when the transcribed text ends with a cancel phrase, such as "nevermind that".
No skill gets the command.

For example, "can you tell me the...ummm...oh, nevermind that" ends with "nevermind that".
The assistant runs no intent.
It plays a cancel sound when you configure one: see [The result of a match](docs/matching.md#the-result-of-a-match).

## Install

```bash
uv pip install --prerelease=allow ovos-utterance-plugin-cancel
```

The option is necessary because the stable release 0.2.8 registers under the entry point group `ovos.utterance.transformer`.
`ovos-plugin-manager` 2.2.0 and later read the group `opm.transformer.text`, so they do not load that release.

Run the command in the environment that runs OpenVoiceOS, then restart `ovos-core`.

## Configuration

The plugin loads when its entry point name is in the `utterance_transformers` section of `mycroft.conf`.

```json
{
  "utterance_transformers": {
    "ovos-utterance-cancel-plugin": {}
  }
}
```

The key is `ovos-utterance-cancel-plugin`.
It is not the package name.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `active` | `true` | `false` stops the load of the plugin. |

The plugin reads no key of its own.

The default `mycroft.conf` of `ovos-config` 3.5.1a1 and later has this entry.
The default of `ovos-config` 2.1.1 has the key `ovos-utterance-plugin-cancel`, which matches no entry point.
With that release, add the entry above to your `mycroft.conf`.

## Example

The plugin also works from Python.

```python
from ovos_utterance_plugin_cancel import NevermindPlugin

plugin = NevermindPlugin()
print(plugin.transform(["cancel that"], {"lang": "en-US"}))
print(plugin.transform(["turn on the lights"], {"lang": "en-US"}))
```

```text
([], {'canceled': True, 'cancel_reason': 'stop_word', 'cancel_word': 'cancel that'})
(['turn on the lights'], {})
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Matching](docs/matching.md) | which utterances the plugin drops, what occurs next, and the known limits |
| [Languages](docs/languages.md) | the supported languages, with a cancel phrase for each |
| [Python API](docs/python.md) | the class, its methods and the context keys it reads |
| [OVOS technical manual: Utterance Transformers](https://openvoiceos.github.io/beta-technical-manual/utterance-transformers/) | how utterance transformers work in OpenVoiceOS |

## Related plugins

- [ovos-utterance-normalizer](https://github.com/OpenVoiceOS/ovos-utterance-normalizer) normalizes utterances.
- [ovos-utterance-corrections-plugin](https://github.com/OpenVoiceOS/ovos-utterance-corrections-plugin) applies corrections to utterances.

[Position in the chain](docs/matching.md#position-in-the-chain) tells you the order in which these plugins run.

## Credits

- penrods: the [proposal in mycroft-core](https://github.com/MycroftAI/mycroft-core/pull/1274)
- [NeonGecko](https://github.com/NeonGeckoCom/neon-utterance-plugin-cancel): the original plugin

## License

The package metadata states Apache-2.0. See [LICENSE](LICENSE).
The source file `ovos_utterance_plugin_cancel/__init__.py` also carries a redistribution notice of Neongecko.com Inc.
