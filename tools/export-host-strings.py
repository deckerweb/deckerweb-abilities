#!/usr/bin/env python3
"""Export host-owned translation templates and compilable EN/Du/Sie catalogs."""
from pathlib import Path
import argparse,json,re,struct
p=argparse.ArgumentParser();p.add_argument('domain');p.add_argument('destination');p.add_argument('--include-sample-admin',action='store_true');a=p.parse_args()
if not re.fullmatch('[a-z0-9-]+',a.domain):raise SystemExit('Invalid textdomain')
root=Path(__file__).resolve().parents[1];src=root/'development/deckerweb-abilities/messages.json'
if not src.exists():src=root/'component/messages.json'
if not src.exists():src=root/'messages.json'
m=json.loads(src.read_text())
health=src.parent/'integration/site-health-messages.json'
if health.exists():
 extra=json.loads(health.read_text())
 for loc,values in extra.items():m[loc].update({('site_health_'+k if loc=='en_US' else k):v for k,v in values.items()})
if a.include_sample_admin:
 extra=json.loads((src.parent/'examples/admin-messages.json').read_text())
 for loc,values in extra.items():m[loc].update({('sample_'+k if loc=='en_US' else k):v for k,v in values.items()})
out=Path(a.destination);out.mkdir(parents=True,exist_ok=True)
q=lambda s:json.dumps(s,ensure_ascii=False)
php=["<?php",'/** Host-owned translation adapter. Copyright 2026 David Decker – DECKERWEB. SPDX-License-Identifier: GPL-2.0-or-later */',"defined( 'ABSPATH' ) || exit;",'/** @param string $source Fixed English component message. @return string Host-localized message. */','return static function ( string $source ): string {',' return match ( $source ) {']
for s in m['en_US'].values():php.append('  '+q(s)+' => __( '+q(s)+', '+q(a.domain)+' ),')
php+=['  default => $source,',' };','};']
(out/'translate.php').write_text('\n'.join(php)+'\n')
# GNU MO format, little endian. Host merges entries into its own catalogs at integration.
def mo(values):
 keys=sorted(values);ids=b'';strs=b'';ot=[];tt=[];offset=28+16*len(keys)
 for k in keys:
  b=k.encode();ot.append((len(b),offset+len(ids)));ids+=b+b'\0'
 offset+=len(ids)
 for k in keys:
  b=values[k].encode();tt.append((len(b),offset+len(strs)));strs+=b+b'\0'
 return struct.pack('<7I',0x950412de,0,len(keys),28,28+8*len(keys),0,0)+b''.join(struct.pack('<2I',*x) for x in ot+tt)+ids+strs
for loc in ['en_US','de_DE','de_DE_formal']:
 vals={s:('' if loc=='en_US' else m[loc][s]) for s in m['en_US'].values()}
 header='Project-Id-Version: deckerweb Abilities 0.1.0\nContent-Type: text/plain; charset=UTF-8\nLanguage: '+loc+'\n'
 entries=['msgid ""','msgstr '+q(header),'']
 for s,t in vals.items():entries+=['msgid '+q(s),'msgstr '+q(t),'']
 (out/(a.domain+('.pot' if loc=='en_US' else '-'+loc+'.po'))).write_text('\n'.join(entries))
 if loc!='en_US':
  (out/(a.domain+'-'+loc+'.mo')).write_bytes(mo({'':header,**vals}))
  quote=lambda s:"'"+s.replace("\\","\\\\").replace("'","\\'")+"'"
  data=["<?php", "/** Host-owned WordPress translation catalog. */", "return array(", " 'project-id-version' => 'deckerweb Abilities 0.1.0',", " 'language' => "+quote(loc)+",", " 'plural-forms' => 'nplurals=2; plural=(n != 1);',", " 'messages' => array("]
  data += ['  '+quote(s)+' => '+quote(t)+',' for s,t in vals.items()]
  data += [" ),", ");", ""]
  (out/(a.domain+'-'+loc+'.l10n.php')).write_text('\n'.join(data))
print('Host domain resources exported:',a.domain)
