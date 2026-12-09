#!/usr/bin/env python3
"""Build a local integration kit with explicit file lists; never publish or modify a host."""
from pathlib import Path
import argparse,hashlib,json,re,zipfile


def main():
    """Validate runtime integrity and write one new deterministic developer archive."""
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True,help='New local ZIP path; existing files are preserved.')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    if args.output.exists():
        parser.error('Output already exists; choose a new path.')
    manifest=json.loads((root/'compatibility.json').read_text())
    runtime=['bootstrap.php','compatibility.json','LICENSE.txt',*manifest['hashes']]
    names=set(runtime+['README.md','README-de.md','SECURITY.md','SECURITY-de.md','messages.json','tools/export-host-strings.py','tools/check-host.php'])
    for folder,patterns in [('docs',['*.md']),('integration',['*.php','*.json']),('examples',['*.php','*.json'])]:
        for pattern in patterns:
            names.update(str(p.relative_to(root)) for p in (root/folder).glob(pattern) if p.is_file())
    for name,digest in manifest['hashes'].items():
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Runtime integrity mismatch: '+name)
    files={}
    for name in sorted(names):
        data=(root/name).read_bytes()
        if name.endswith('.md'):
            text=data.decode()
            text=re.sub(r'\]\((?:\.\./)?(assets-github/[^)]+)\)',lambda m:'](https://raw.githubusercontent.com/deckerweb/deckerweb-abilities/main/'+m[1]+')',text)
            data=text.encode()
        if re.search(rb'/Users/|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|treffpunkt-ev|Castivon|castivon',data):
            raise ValueError('Private-content marker in '+name)
        files[name]=data
    files['package-files.json']=(json.dumps({'runtime_version':manifest['version'],'standalone_plugin':False,'files':{n:hashlib.sha256(b).hexdigest() for n,b in files.items()}},indent=2)+'\n').encode()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(args.output,'x',zipfile.ZIP_DEFLATED) as archive:
        for name,data in sorted(files.items()):
            entry=zipfile.ZipInfo('deckerweb-abilities/'+name,(2026,1,1,0,0,0))
            entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16
            archive.writestr(entry,data)
    with zipfile.ZipFile(args.output) as archive:
        if archive.testzip() is not None:
            raise ValueError('Archive CRC failure')
        for name,data in files.items():
            if archive.read('deckerweb-abilities/'+name)!=data:
                raise ValueError('Archive content mismatch')
    digest=hashlib.sha256(args.output.read_bytes()).hexdigest()
    args.output.with_suffix('.zip.sha256').write_text(digest+'  '+args.output.name+'\n')
    print(json.dumps({'files':len(files),'sha256':digest,'runtime_version':manifest['version'],'published':False}))


if __name__=='__main__':
    main()
