import sys,json
d=json.loads(sys.stdin.buffer.read().decode('utf-8','replace'))
r=d.get('result',{}).get('result')
x=r if isinstance(r,str) else json.dumps(d,ensure_ascii=False)
sys.stdout.buffer.write(x.encode('utf-8','replace')+b"\n")
