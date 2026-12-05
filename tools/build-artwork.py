from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import xml.etree.ElementTree as ET
import resvg_py,html,json,shutil,hashlib
root=Path(__file__).resolve().parents[1];out=root/'assets-github';src=root/'assets-source/templates';fontdir=root/'assets-source/fonts';out.mkdir(exist_ok=True)
fonts={w:instantiateVariableFont(TTFont(fontdir/'NunitoSans.ttf'),{'wght':w,'wdth':100,'opsz':12,'YTLC':500},inplace=True)for w in [500,600]}
def kern(f,l,r):
 if not l or 'GPOS'not in f:return 0
 t=f['GPOS'].table;indices=set(i for x in t.FeatureList.FeatureRecord if x.FeatureTag=='kern'for i in x.Feature.LookupListIndex);total=0
 for i in indices:
  for sub in t.LookupList.Lookup[i].SubTable:
   if hasattr(sub,'ExtSubTable'):sub=sub.ExtSubTable
   if not hasattr(sub,'Coverage')or l not in sub.Coverage.glyphs:continue
   value=None
   if sub.Format==1:
    for p in sub.PairSet[sub.Coverage.glyphs.index(l)].PairValueRecord:
     if p.SecondGlyph==r:value=p.Value1;break
   elif sub.Format==2:
    c1=sub.ClassDef1.classDefs.get(l,0);c2=sub.ClassDef2.classDefs.get(r,0);value=sub.Class1Record[c1].Class2Record[c2].Value1
   if value:total+=getattr(value,'XAdvance',0)or 0
 return total
metrics=[]
def text(s,x,y,size,weight,tracking=0,color='#fff'):
 f=fonts[weight];gs=f.getGlyphSet();cm=f.getBestCmap();scale=size/f['head'].unitsPerEm;parts=[];cursor=0;last=None;bounds=[]
 for index,c in enumerate(s):
  name=cm[ord(c)];cursor+=kern(f,last,name);g=gs[name];pen=SVGPathPen(gs);g.draw(pen)
  if pen.getCommands():parts.append(f'<path transform="translate({cursor:.4f} 0)" d="{pen.getCommands()}"/>')
  bp=BoundsPen(gs);g.draw(bp)
  if bp.bounds:
   a,b,c1,d=bp.bounds;bounds.append((x+(cursor+a)*scale,y-d*scale,x+(cursor+c1)*scale,y-b*scale))
  cursor+=g.width+(tracking/scale if index<len(s)-1 else 0);last=name
 box=[min(v[0]for v in bounds),min(v[1]for v in bounds),max(v[2]for v in bounds),max(v[3]for v in bounds)];assert box[0]>=0 and box[2]<=1280 and box[1]>=112.746114 and box[3]<=527.253886,(s,box)
 metrics.append({'text':s,'font':'Nunito Sans','size_px':size,'weight':weight,'letter_spacing_px':tracking,'baseline':[x,y],'bounds':box})
 return f'<g aria-label="{html.escape(s)}" fill="{color}" transform="translate({x} {y}) scale({scale} {-scale})">'+''.join(parts)+'</g>'
ET.register_namespace('','http://www.w3.org/2000/svg')
for lang in ['de','en']:
 root=ET.parse(src/f'banner-{lang}.svg').getroot()
 for child in list(root):
  if child.tag.endswith('}g')and child.get('aria-label'):root.remove(child)
 body=''.join(ET.tostring(child,encoding='unicode')for child in root)
 slogan='Klare Funktionen. Kontrollierter Zugriff.'if lang=='de'else'Clear functions. Controlled access.'
 # Shared text hierarchy; footer remains inside the common center crop.
 body+=text('deckerweb',488,258,77,600,-2)+text('Abilities',488,365,103,600,-3)+text(slogan,492,437,36,500,0,'#d8d6ff')+text('deckerweb',1087,509,28,600,-1)
 banner=f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640" role="img" aria-label="deckerweb Abilities – {slogan}">{body}</svg>'
 (out/f'banner-{lang}.svg').write_text(banner)
 for w,h in [(1280,640),(2560,1280)]:(out/f'banner-{lang}-{w}x{h}.png').write_bytes(resvg_py.svg_to_bytes(svg_string=banner,width=w,height=h))
 crop=banner.replace('width="1280" height="640" viewBox="0 0 1280 640"','width="1544" height="500" viewBox="0 112.746114 1280 414.507772"',1)
 (out/f'banner-{lang}-1544x500.svg').write_text(crop)
 for w,h in [(1544,500),(772,250)]:(out/f'banner-{lang}-{w}x{h}.png').write_bytes(resvg_py.svg_to_bytes(svg_string=crop,width=w,height=h))
(out/'design.json').write_text(json.dumps({'font':'Nunito Sans','font_license':'SIL OFL 1.1','banner_size':[1280,640],'icon_sizes':[128,256,512,1024],'svg_text':'outlines','external_resources':False},indent=2))
for lang in ['en','de']:shutil.copy2(out/f'banner-{lang}-1280x640.png',out/f'banner-{lang}.png')
print(out)
