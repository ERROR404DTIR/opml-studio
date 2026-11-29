import argparse, json, sys, xml.etree.ElementTree as ET
from pathlib import Path

def read_opml(path):
    root=ET.parse(path).getroot()
    if root.tag!='opml': raise ValueError('Root element must be <opml>.')
    body=root.find('body')
    if body is None: raise ValueError('OPML document has no <body>.')
    feeds=[]; findings=[]; seen=set()
    for node in body.iter('outline'):
        url=(node.get('xmlUrl') or node.get('xmlurl') or '').strip()
        if not url: continue
        title=(node.get('title') or node.get('text') or url).strip()
        typ=(node.get('type') or 'rss').strip().lower()
        if not url.startswith(('http://','https://')): findings.append(f'Non-HTTP feed URL: {url}')
        if url in seen: findings.append(f'Duplicate feed URL: {url}')
        seen.add(url); feeds.append({'title':title,'xmlUrl':url,'type':typ,'htmlUrl':node.get('htmlUrl','')})
    return feeds,findings

def merge_files(paths):
    merged=[]; seen=set(); warnings=[]
    for path in paths:
        feeds,notes=read_opml(path); warnings.extend(f'{path}: {n}' for n in notes)
        for f in feeds:
            if f['xmlUrl'] not in seen: seen.add(f['xmlUrl']); merged.append(f)
    return merged,warnings

def write_opml(feeds,path,title='Merged subscriptions'):
    root=ET.Element('opml',version='2.0'); head=ET.SubElement(root,'head'); ET.SubElement(head,'title').text=title; body=ET.SubElement(root,'body')
    for f in feeds: ET.SubElement(body,'outline',text=f['title'],title=f['title'],type=f['type'],xmlUrl=f['xmlUrl'],**({'htmlUrl':f['htmlUrl']} if f['htmlUrl'] else {}))
    ET.indent(root,space='  '); ET.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)

def main(argv=None):
    ap=argparse.ArgumentParser(description='Validate and merge OPML feed lists without fetching feeds.')
    sub=ap.add_subparsers(dest='cmd'); v=sub.add_parser('validate'); v.add_argument('file'); v.add_argument('--json',action='store_true')
    m=sub.add_parser('merge'); m.add_argument('output'); m.add_argument('files',nargs='+'); m.add_argument('--title',default='Merged subscriptions')
    ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args(argv)
    if a.self_test:
        import unittest; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests')); return 0 if r.wasSuccessful() else 1
    if a.cmd=='validate':
        try: feeds,notes=read_opml(a.file)
        except (OSError,ET.ParseError,ValueError) as e: print(f'error: {e}',file=sys.stderr); return 2
        result={'feeds':len(feeds),'warnings':notes}
        print(json.dumps(result,indent=2) if a.json else f"{len(feeds)} feeds · {len(notes)} warnings")
        for note in notes: print(f'WARN: {note}')
        return 1 if notes else 0
    if a.cmd=='merge':
        try: feeds,notes=merge_files(a.files); write_opml(feeds,a.output,a.title)
        except (OSError,ET.ParseError,ValueError) as e: print(f'error: {e}',file=sys.stderr); return 2
        print(f'Wrote {len(feeds)} unique feeds to {a.output}; {len(notes)} source warnings.')
        return 0
    ap.print_help(); return 2
if __name__=='__main__': raise SystemExit(main())
