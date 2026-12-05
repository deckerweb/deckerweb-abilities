# Maintaining the documentation / Dokumentation pflegen

`content.json` contains the maintained English/German guide and changelog content. `tools/build-documentation.py` generates the two repository Readmes, introductory guides and an optional Wiki export. The detailed integration contracts and security policies are maintained alongside their translations in `docs/` and the repository root.

Run `python3 tools/build-documentation.py`. To prepare a Wiki checkout, use `--wiki-dir /path/to/wiki`. The exporter rewrites guide links to native Wiki page names and source links to repository files. A generated export does not publish itself.

`content.json` enthält die gepflegten englischen und deutschen Anleitungs- und Changelogtexte. `tools/build-documentation.py` erzeugt die beiden Repository-Readmes, Einstiegsseiten und optional einen Wiki-Export. Die ausführlichen Integrationsverträge und Sicherheitsrichtlinien werden mit ihren Übersetzungen unter `docs/` beziehungsweise im Repository-Stamm gepflegt.

Aufruf: `python3 tools/build-documentation.py`. Mit `--wiki-dir /pfad/zum/wiki` wird ein Wiki-Checkout vorbereitet. Der Exporter setzt Anleitungslinks auf native Wiki-Seitennamen und Quellverweise auf Repository-Dateien um. Ein erzeugter Export veröffentlicht sich nicht selbst.
