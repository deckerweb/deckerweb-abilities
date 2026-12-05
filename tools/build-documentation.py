#!/usr/bin/env python3
"""Generate bilingual introductions, guides and a Wiki export from maintained content."""
from pathlib import Path
import json,re,argparse
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--wiki-dir',type=Path);args=parser.parse_args()
root=Path(__file__).resolve().parents[1];content=json.loads((root/'documentation/content.json').read_text());repo='https://github.com/deckerweb/deckerweb-abilities';pages=content['pages']
names={'GETTING-STARTED':'Getting-started','USAGE':'Usage','FAQ':'FAQ','INTEGRATION':'Integration','TRANSPORTS':'Connections','TROUBLESHOOTING':'Troubleshooting','CHANGELOG':'Changelog'}
order=['GETTING-STARTED','USAGE','FAQ','INTEGRATION','TRANSPORTS','TROUBLESHOOTING','CHANGELOG']
for key,item in pages.items():
 for lang,values in item.items():
  de=lang=='de';suffix='-de'if de else '';other=key+'.md'if de else key+'-de.md'
  nav=f'[English]({other})'if de else f'[Deutsch]({other})'
  home='[Dokumentation](README-de.md)'if de else'[Documentation](README.md)'
  (root/'docs'/f'{key}{suffix}.md').write_text('# '+values['title']+'\n\n'+nav+' · '+home+'\n\n'+values['body']+'\n')
for lang in ['en','de']:
 de=lang=='de';s='-de'if de else'';other='README.md'if de else'README-de.md';switch=f'[English]({other})'if de else f'[Deutsch]({other})'
 title={k:pages[k][lang]['title']if k in pages else('Integrationsvertrag'if k=='INTEGRATION'else'Verbindungen und Diagnose')if de else('Integration contract'if k=='INTEGRATION'else'Connections and diagnostics')for k in order}
 intro='Gemeinsame WordPress-Abilities für ausdrücklich freigegebene Pluginfunktionen.'if de else'Shared WordPress Abilities for explicitly authorized plugin functions.'
 overview='''deckerweb Abilities verbindet klar definierte Pluginfunktionen mit der nativen WordPress Abilities API. Das Host-Plugin bestimmt, was gelesen oder verändert werden darf; die Komponente übernimmt gemeinsame Registrierung, wiederholte Rechteprüfung und den Ablauf bestätigter Änderungsvorschläge.

Die Komponente wird in ein Host-Plugin eingebettet. Sie ist kein eigenständig aktivierbares Plugin, kein KI-Provider und kein zusätzlicher MCP-Server.'''if de else'''deckerweb Abilities connects clearly defined plugin functions to the native WordPress Abilities API. The host plugin decides which data and actions it exposes; the component supplies shared registration, repeated authorization and the protocol for confirmed change proposals.

It is embedded in a host plugin. It is not a standalone plugin to activate, an AI provider or an additional MCP server.'''
 status='''Quellversion **0.1.0** · WordPress **6.9+** · PHP **8.2+** · [GPL v2 oder höher](LICENSE.txt).

**Einsatzstand:** Die produktive Abnahme gilt für den ausdrücklich freigegebenen rein lesenden Hostvertrag. Vorschau und bestätigte Änderungen sind implementiert und dokumentiert; ihre Verwendung benötigt die Abnahme der jeweiligen Fachoperation im Host. Es gibt noch kein GitHub-Release.'''if de else'''Source version **0.1.0** · WordPress **6.9+** · PHP **8.2+** · [GPL v2 or later](LICENSE.txt).

**Use status:** Production acceptance covers the explicitly approved read-only host contract. Preview and confirmed-change mechanisms are implemented and documented; using them requires acceptance of the concrete host operation. No GitHub release has been published.'''
 features=['Native Abilities mit getrennten REST-/MCP-Sichtbarkeitswerten.','Explizite Funktionsfreigaben und erneute Benutzer-, Objekt- und Kontextprüfung.','Reine Vorschau und getrennte, ablaufende Änderungsvorschläge.','Persönliche Bestätigung, bedingtes Anwenden und Ergebnisabgleich.','Gemeinsame Runtime für mehrere Hosts mit kontrollierter Versionsauswahl.','Englische Quelle und deutsche Du-/Sie-Übersetzungen über die Host-Textdomain.']if de else['Native abilities with separate REST/MCP visibility.','Explicit function grants and repeated account, object and context checks.','Pure previews and separate, expiring change proposals.','Personal confirmation, conditional application and result reconciliation.','Shared runtime for multiple hosts with controlled version selection.','English source and informal/formal German translations through the host textdomain.']
 faq=[('Wie installiere ich das?','Verwende ein unterstützendes Host-Plugin. Dieses Repository wird nicht als eigenständiges Plugin hochgeladen. Entwickler beginnen mit dem [Leseadapter](examples/read-only-host.php).'),('Brauche ich WPVibe oder MCP Adapter?','Die Komponente legt native Abilities an. WPVibe und der offizielle MCP Adapter sind separate Zugänge; keiner wird automatisch installiert oder verbunden.'),('Erlaubt ein Leseschalter auch Schreiben?','Nein. Nur die vom Host angebotenen und ausdrücklich freigegebenen Funktionen sind zugänglich. Sichtbarkeit allein erlaubt keine Ausführung.'),('Ist eine Bestätigung schon die Änderung?','Nein. Sie gilt nur für den konkreten Vorschlag; ein getrennter Aufruf wendet ihn nach erneuter Prüfung an. Eine pauschale Rücknahme ist nicht garantiert.'),('Wo finde ich Beispiele und Hilfe?','Unter [Erste Schritte](docs/GETTING-STARTED-de.md), im [Integrationsvertrag](docs/INTEGRATION-de.md) und in [Fragen nach Themen](docs/FAQ-de.md).')]if de else[('How do I install it?','Use a supporting host plugin. Do not upload this repository as a standalone plugin. Developers can start with the [read adapter](examples/read-only-host.php).'),('Do I need WPVibe or MCP Adapter?','The component creates native abilities. WPVibe and the official MCP Adapter are separate access paths; neither is installed or connected automatically.'),('Does a read switch enable writes?','No. Only functions offered and explicitly granted by the host are accessible. Visibility alone never grants execution.'),('Is confirmation already the change?','No. It applies to one exact proposal. A separate call applies it after fresh checks. Universal rollback is not guaranteed.'),('Where are the examples and help?','Start with [Getting started](docs/GETTING-STARTED.md), the [integration contract](docs/INTEGRATION.md) and [questions by topic](docs/FAQ.md).')]
 sec='Sicherheitsprobleme bitte [privat melden](SECURITY-de.md). Für nicht vertrauliche Fehler stehen [Issues]('+repo+'/issues) bereit, für Fragen [Discussions]('+repo+'/discussions).'if de else'Report security problems [privately](SECURITY.md). Use [Issues]('+repo+'/issues) for non-sensitive bugs and [Discussions]('+repo+'/discussions) for questions.'
 install='Websitebetreiber: KI-/Assistenzfreigabe im Host prüfen und nur die benötigte Lesefunktion einschalten. Entwickler: vollständige Runtime einbetten, Host vor `plugins_loaded` anmelden und Rechte am konkreten Ziel prüfen. Die [Erste-Schritte-Anleitung](docs/GETTING-STARTED-de.md) führt beide Wege getrennt aus.'if de else'Website operators: inspect the host AI/assistant settings and enable only the intended read function. Developers: embed the complete runtime, register the host before `plugins_loaded` and check rights on the concrete target. [Getting started](docs/GETTING-STARTED.md) separates both paths.'
 toc='[Auf einen Blick](#auf-einen-blick) · [Einstieg](#einstieg) · [Dokumentation](#dokumentation) · [FAQ](#faq) · [Änderungen](#änderungen) · [Hilfe](#hilfe-und-sicherheit)'if de else'[At a glance](#at-a-glance) · [Getting started](#getting-started) · [Documentation](#documentation) · [FAQ](#faq) · [Changelog](#changelog) · [Help](#help-and-security)'
 parts=['# deckerweb Abilities',switch,f'![deckerweb Abilities](assets-github/banner-{lang}.png)', '## Kurzvorstellung'if de else'## About',intro+'\n\n'+overview,status,'[Wiki]('+repo+'/wiki) · [Repository]('+repo+') · [Dokumentation](docs/README-de.md)'if de else'[Wiki]('+repo+'/wiki) · [Repository]('+repo+') · [Documentation](docs/README.md)',toc,'## Auf einen Blick'if de else'## At a glance','\n'.join('- '+v for v in features),'## Einstieg'if de else'## Getting started',install,'## Dokumentation'if de else'## Documentation','\n'.join('- ['+title[k]+'](docs/'+k+s+'.md)'for k in order),'## Funktionen im Überblick'if de else'## Feature highlights',('**Klare Fachschnittstelle.** Erlaubte Eingaben und Ausgaben stehen im jeweiligen Schema; keine beliebigen Datei-, SQL- oder PHP-Werkzeuge.\n\n**Kontrollierter Zugang.** Der Host prüft Konto und Zielobjekt. Metadaten machen eine Funktion sichtbar, erteilen aber keine Berechtigung.\n\n**Nachvollziehbare Änderungen.** Vorschlag, persönliche Bestätigung und Anwenden bleiben getrennt. Unklare Ausgänge werden nicht automatisch wiederholt.'if de else'**Clear domain interface.** Allowed inputs and outputs are defined by schemas, without arbitrary file, SQL or PHP tools.\n\n**Controlled access.** The host checks the account and target. Metadata makes a function visible; it does not authorize it.\n\n**Explicit changes.** Proposal, personal confirmation and application stay separate. Uncertain outcomes are not retried automatically.'),'## FAQ']
 for q,a in faq:parts+=['### '+q,a]
 parts+=['## Änderungen'if de else'## Changelog',pages['CHANGELOG'][lang]['body'].replace('## 0.1.0','### 0.1.0'),'## Zum Projekt'if de else'## About the project',('Entwickelt und gepflegt von David Decker – DECKERWEB. Die gemeinsame Grundlage hält Fachfunktionen im jeweiligen Plugin und macht wiederkehrende Zugangs- und Prüfverfahren wiederverwendbar.'if de else'Developed and maintained by David Decker – DECKERWEB. The shared foundation keeps domain functions in their own plugins and makes common access and verification procedures reusable.'),'## Hilfe und Sicherheit'if de else'## Help and security',sec,('Unterstützung: [Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb).'if de else'Support this work: [Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb).'),'© 2026 David Decker – DECKERWEB. '+('Komponente und eigene Grafikformen: GPL v2 oder höher. Schrift: Nunito Sans, SIL OFL 1.1; [Lizenz](assets-github/FONT-LICENSE.txt).'if de else'Component and original graphic shapes: GPL v2 or later. Font: Nunito Sans, SIL OFL 1.1; [license](assets-github/FONT-LICENSE.txt).')]
 (root/('README'+s+'.md')).write_text('\n\n'.join(parts)+'\n')
 index=['# '+('Dokumentation'if de else'Documentation'),'[English](README.md)'if de else'[Deutsch](README-de.md)',intro,('Für die Websitebedienung mit „Erste Schritte“ beginnen; für einen eigenen Host anschließend den Integrationsvertrag lesen.'if de else'Start with Getting started to use a host; read the integration contract when building one.'),'\n'.join('- ['+title[k]+']('+k+s+'.md)'for k in order),'[Repository]('+repo+') · [Wiki]('+repo+'/wiki)']
 (root/'docs'/('README'+s+'.md')).write_text('\n\n'.join(index)+'\n')
if args.wiki_dir:
 wiki=args.wiki_dir;wiki.mkdir(parents=True,exist_ok=True)
 mapping={k+suffix+'.md':names[k]+('-Deutsch'if suffix else'-English')for k in order for suffix in ['','-de']}
 mapping.update({'README.md':'Home','README-de.md':'Home'})
 def convert(body):
  def link(m):
   label,target=m.groups()
   if '://'in target or target.startswith('#'):return m[0]
   path,sep,frag=target.partition('#')
   if path in mapping:new=mapping[path]
   elif path.startswith('../'):new=repo+'/blob/main/'+path[3:]
   else:new=repo+'/blob/main/docs/'+path
   return '['+label+']('+new+(sep+frag if sep else'')+')'
  return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,body)
 for k in order:
  for lang in ['en','de']:
   s='-de'if lang=='de'else'';name=names[k]+('-Deutsch'if s else'-English');text=(root/'docs'/(k+s+'.md')).read_text();(wiki/(name+'.md')).write_text(convert(text))
 home='# deckerweb Abilities\n\n![deckerweb Abilities](https://raw.githubusercontent.com/deckerweb/deckerweb-abilities/main/assets-github/banner-en.png)\n\n## English\n\nClear functions. Controlled access. Start with [Getting started](Getting-started-English), then choose the [usage guide](Usage-English) or [developer integration](Integration-English).\n\n## Deutsch\n\nKlare Funktionen. Kontrollierter Zugriff. Beginne mit [Erste Schritte](Getting-started-Deutsch); anschließend helfen [Nutzung](Usage-Deutsch) und [Integration für Entwickler](Integration-Deutsch).\n\nThis is an embedded component, not a standalone plugin. / Dies ist eine eingebettete Komponente, kein eigenständiges Plugin.\n'
 (wiki/'Home.md').write_text(home)
 sidebar=[]
 for lang,label in [('en','English'),('de','Deutsch')]:
  sidebar+=['## '+label,'']
  for k in order:
   title=pages[k][lang]['title']if k in pages else ('Integration contract'if k=='INTEGRATION'else'Connections and diagnostics')if lang=='en'else('Integrationsvertrag'if k=='INTEGRATION'else'Verbindungen und Diagnose')
   sidebar+=['- ['+title+']('+names[k]+('-Deutsch'if lang=='de'else'-English')+')']
  sidebar+=['']
 (wiki/'_Sidebar.md').write_text('\n'.join(sidebar))
 (wiki/'_Footer.md').write_text('**deckerweb Abilities · Documentation / Dokumentation**\n\n[Wiki home / Wiki-Startseite](Home) · [Repository]('+repo+') · [Downloads & Releases]('+repo+'/releases)\n\n[Help & bugs / Hilfe & Fehler]('+repo+'/issues) · [Discussions / Austausch]('+repo+'/discussions) · [Security / Sicherheit]('+repo+'/security/policy)\n\n© 2026 David Decker – DECKERWEB.  \nComponent / Komponente: [GPL v2 or later / GPL v2 oder höher](https://www.gnu.org/licenses/gpl-2.0.html).\n')
print('Readmes and guides generated'+('; Wiki export ready.'if args.wiki_dir else'.'))
