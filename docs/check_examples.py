#!/usr/bin/env python3
"""Compare the tables and examples of the docs with the source files.

Reads files only. It never imports the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "ovos_utterance_plugin_cancel"
LOCALE = PACKAGE / "locale"
SOURCE = (PACKAGE / "__init__.py").read_text(encoding="utf-8")
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
# a language with no directory of its own, and the directory the loader picks
FALLBACK = {"es-CO": "es-ES"}

errors = []


def check(ok, what):
    if not ok:
        errors.append(what)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(page, header):
    """Body rows of the table whose first line starts with ``header``."""
    lines = read(page).splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(header)), None)
    if start is None:
        errors.append(f"{page}: no table {header!r}")
        return []
    body = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        body.append([cell.strip() for cell in line.strip("|").split(" | ")])
    return body


def code(cell):
    return cell.strip().strip("`")


def expand(line):
    """Expand ``(a|b)`` groups, innermost first."""
    group = re.search(r"\(([^()]*)\)", line)
    if not group:
        return [" ".join(line.split())]
    return [sample
            for option in group.group(1).split("|")
            for sample in expand(line[:group.start()] + option + line[group.end():])]


def phrases(lang, name):
    path = LOCALE / lang / name
    if not path.is_file():
        return set()
    return {sample
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
            for sample in expand(line.strip())}


locales = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())

# language table
table = rows("docs/languages.md", "| Language | Directory |")
listed = [code(r[0]) for r in table]
check(listed[:len(LEADERS)] == LEADERS, "languages: leader languages are not first, in order")
check(listed[len(LEADERS):] == sorted(set(locales) - set(LEADERS)),
      "languages: the other rows differ from the locale directories")
for lang, directory, phrase, veto in table:
    lang, directory = code(lang), code(directory)
    if directory == "not supported":
        check(lang not in locales, f"languages: {lang} has a directory")
        continue
    check(directory == FALLBACK.get(lang, lang) and directory in locales,
          f"languages: {lang} row names the directory {directory}")
    check(code(phrase) in phrases(directory, "cancel.voc"),
          f"languages: {phrase} is not a {directory} cancel phrase")
    vetoes = phrases(directory, "cancel.blacklist")
    check(code(veto) in vetoes if vetoes else veto == "none",
          f"languages: {veto} is not right for the {directory} veto list")
count = re.search(r"in (\d+) locale directories", read("docs/index.md"))
check(count is not None and int(count.group(1)) == len(locales), "index: locale count")
print(f"languages: {len(table)} rows against {len(locales)} locale directories")

# utterance examples, with the rule of transform()
check("utterance.startswith(p)" in SOURCE and "utterance.endswith(nevermind)" in SOURCE,
      "matching: the rule of transform() changed")
examples = rows("docs/matching.md", "| Language | Utterance |")
for lang, utterance, result in examples:
    lang, utterance = code(lang), code(utterance)
    vetoed = utterance.startswith(tuple(phrases(lang, "cancel.blacklist")))
    dropped = not vetoed and utterance.endswith(tuple(phrases(lang, "cancel.voc")))
    check(result == ("dropped" if dropped else "passes"), f"matching: {utterance!r} is not {result}")
print(f"matching: {len(examples)} utterances against cancel.voc and cancel.blacklist")

# context keys of the cancel return
tree = ast.parse(SOURCE)
plugin = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "NevermindPlugin")
methods = {n.name: n for n in plugin.body if isinstance(n, ast.FunctionDef)}
returned = next(n for n in ast.walk(methods["transform"]) if isinstance(n, ast.Dict) and n.keys)
context = {key.value: repr(value.value) if isinstance(value, ast.Constant) else None
           for key, value in zip(returned.keys, returned.values)}
keys = rows("docs/matching.md", "| Context key |")
check([code(r[0]) for r in keys] == list(context), "matching: context keys differ")
for key, value in keys:
    expected = context.get(code(key))
    check(expected is None or code(value) == expected, f"matching: value of {key}")
for line in re.findall(r"^\(\[\], (\{.*\})\)$", read("README.md"), re.M):
    output = ast.literal_eval(line)
    check(list(output) == list(context), "README: output keys differ")
    check(all(context[k] in (None, repr(v)) for k, v in output.items() if k in context),
          "README: output values differ")
    check(output.get("cancel_word") in phrases("en-US", "cancel.voc"), "README: cancel_word")
print(f"context: {len(context)} keys")

# signatures
signatures = {}
for name, node in methods.items():
    args = node.args.args[1:]
    defaults = [None] * (len(args) - len(node.args.defaults)) + node.args.defaults
    shown = ", ".join(a.arg if d is None else f"{a.arg}={json.dumps(d.value).replace('null', 'None')}"
                      for a, d in zip(args, defaults))
    signatures["NevermindPlugin" if name == "__init__" else name] = shown
api = rows("docs/python.md", "| Signature |")
for row in api:
    name, shown = code(row[0]).rstrip(")").split("(", 1)
    check(signatures.get(name) == shown, f"python: signature of {name}")
check(sorted(code(r[0]).split("(")[0] for r in api) == sorted(signatures), "python: method set")
print(f"python: {len(api)} signatures against {len(signatures)} methods")

# entry point, plugin name and priority
entry = tomllib.loads(read("pyproject.toml"))["project"]["entry-points"]["opm.transformer.text"]
entry_name = next(iter(entry))
config = json.loads(re.search(r"```json\n(.*?)```", read("README.md"), re.S).group(1))
check(list(config["utterance_transformers"]) == [entry_name], "README: config key is not the entry point")
name, priority = (d.value for d in methods["__init__"].args.defaults)
matching = read("docs/matching.md")
check(f"priority {priority}." in matching, "matching: priority")
check(f"`cancel_by` is `{name}`" in matching, "matching: plugin name")
print(f"entry point {entry_name}, name {name}, priority {priority}")

for error in errors:
    print(f"FAIL {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
