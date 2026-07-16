import argparse,sys,unicodedata
from pathlib import Path
def main(argv=None):
 p=argparse.ArgumentParser(prog='text-normalize');p.add_argument('input',nargs='?',default='-');a=p.parse_args(argv)
 try:s=sys.stdin.read() if a.input=='-' else Path(a.input).read_text(encoding='utf-8')
 except (OSError,UnicodeError) as e:print(f'error: {e}',file=sys.stderr);return 2
 n='\n'.join(x.rstrip() for x in unicodedata.normalize('NFC',s).splitlines()) + ('\n' if s.endswith('\n') else '')
 if n==s: print('already normalized');return 0
 print(n,end='');return 1
if __name__=='__main__':raise SystemExit(main())
