"""envoi.py FICHIER URL SORTIE.json : envoi YouTube par morceaux avec reprise"""
import sys,os,time,json,re,urllib.parse,ssl,http.client
f,u,out=sys.argv[1:4];n=os.path.getsize(f);M=128*2**20;P=urllib.parse.urlparse(os.environ['HTTPS_PROXY']);U=urllib.parse.urlparse(u)
ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
def put(h,corps=None):
    c=http.client.HTTPSConnection(P.hostname,P.port,context=ctx,timeout=600)
    a={}
    if P.username:
        import base64;a={'Proxy-Authorization':'Basic '+base64.b64encode(f'{urllib.parse.unquote(P.username)}:{urllib.parse.unquote(P.password or "")}'.encode()).decode()}
    c.set_tunnel(U.hostname,443,headers=a);c.request('PUT',U.path+'?'+U.query,body=corps,headers=h);r=c.getresponse();d=r.read();c.close();return r,d
def ou():
    r,d=put({'Content-Length':'0','Content-Range':f'bytes */{n}'})
    if r.status in(200,201):return n,d
    if r.status!=308:raise SystemExit(f'session {r.status} {d[:300]}')
    g=r.getheader('Range');return (int(g.split('-')[1])+1 if g else 0),None
p,d=ou();e=0;t0=time.time();p0=p
with open(f,'rb') as fh:
    while p<n:
        fh.seek(p);b=fh.read(min(M,n-p))
        try:
            r,d=put({'Content-Length':str(len(b)),'Content-Range':f'bytes {p}-{p+len(b)-1}/{n}','Content-Type':'video/mp4'},b)
            if r.status in(200,201):p=n;break
            if r.status==308:g=r.getheader('Range');p=int(g.split('-')[1])+1 if g else 0;e=0
            elif r.status>=500:raise OSError(r.status)
            else:raise SystemExit(f'refus {r.status} {d[:400]}')
        except (OSError,http.client.HTTPException) as x:
            e+=1;print('coupure',repr(x)[:120],flush=True)
            if e>10:raise SystemExit('trop de coupures')
            time.sleep(min(60,3*2**e));p,d=ou()
        print(f'{p/n:.1%} {(p-p0)/2**20/(time.time()-t0):.1f} Mo/s',flush=True)
j=json.loads(d);json.dump(j,open(out,'w'));print('TERMINE',j['id'],j['snippet']['channelId'],j['status'])
