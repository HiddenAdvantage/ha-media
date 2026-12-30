import sys,json;sys.path.insert(0,'/home/claude/ha-media/2026-12-26/parts/source')
import importlib.util as u
s=u.spec_from_file_location('a','/home/claude/ha-media/2026-12-26/parts/source/al.py');a=u.module_from_spec(s);s.loader.exec_module(a)
S=open('script.txt').read().replace(';','').replace('52','fifty two').split()
r=a.align(sys.argv[1],S);json.dump(r,open('w.json','w'));print(' '.join(f"{i}:{x['text']}@{x['start']:.2f}" for i,x in enumerate(r)))
