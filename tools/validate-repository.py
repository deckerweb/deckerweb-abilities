#!/usr/bin/env python3
"""Check runtime integrity, documentation navigation and native artwork without WordPress."""
from pathlib import Path
import hashlib,json,re,struct,unicodedata,urllib.parse,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];checks=0
m=json.loads((root/'compatibility.json').read_text())
for name,digest in m['hashes'].items():
 assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name;checks+=1

def clean(text):return re.sub(r'```.*?```','',text,flags=re.S)
def slug(text):
 text=re.sub(r'`([^`]+)`',r'\1',text).lower();text=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',text)
 return ''.join(c for c in text if c.isalnum()or c in [' ','-','_']).replace(' ','-')
for p in root.rglob('*.md'):
 if '.git'in p.relative_to(root).parts:continue
 body=clean(p.read_text())
 for target in re.findall(r'!?\[[^]]*\]\(([^)]+)\)',body):
  if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target):continue
  path,_,frag=target.partition('#');dest=(p.parent/urllib.parse.unquote(path)).resolve()if path else p
  assert dest.exists(),(str(p.relative_to(root)),target)
  if frag and dest.suffix=='.md':
   anchors={slug(h)for h in re.findall(r'^#{1,6}\s+(.+)$',clean(dest.read_text()),re.M)}
   assert urllib.parse.unquote(frag)in anchors,(str(p.relative_to(root)),target,anchors)
  checks+=1
 for forbidden in ['/Users/','BEGIN PRIVATE KEY']:
  assert forbidden not in body,(p,forbidden)
for p in (root/'assets-github').glob('*.svg'):
 for e in ET.parse(p).getroot().iter():
  assert e.tag.split('}')[-1]not in ['image','text','script','foreignObject','filter'],p
  for k,v in e.attrib.items():
   if k.split('}')[-1]in['href','src']:assert v.startswith('#'),p
 checks+=1
for p in (root/'assets-github').glob('*.png'):
 raw=p.read_bytes();assert raw[:8]==b'\x89PNG\r\n\x1a\n';width,height=struct.unpack('>II',raw[16:24]);size=re.search(r'(\d+)x(\d+)\.png$',p.name)
 if size:assert(width,height)==tuple(map(int,size.groups())),p
 elif p.name.startswith('banner-'):assert(width,height)==(1280,640),p
 checks+=1
print(json.dumps({'checks_passed':checks,'runtime_manifest_files':len(m['hashes']),'scope':'Runtime hashes, local Markdown targets/anchors, private-content markers, native SVGs and PNG dimensions. Not a WordPress integration test.'}))
