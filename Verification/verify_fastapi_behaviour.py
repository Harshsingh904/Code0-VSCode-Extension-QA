import threading, warnings
warnings.filterwarnings('ignore')
import fastapi
from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks, APIRouter, Security, Response, Query, Header
from fastapi.security import OAuth2PasswordBearer, APIKeyHeader, SecurityScopes
from fastapi.testclient import TestClient
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
def out(k,v): print(f'{k}: {v}')
def counter():
    counter.n+=1; return counter.n
for label,a,b in [('cache default',True,True),('second no-cache',True,False),('first no-cache',False,True)]:
    counter.n=0; app=FastAPI()
    @app.get('/')
    def f(x=Depends(counter,use_cache=a), y=Depends(counter,use_cache=b)): return [x,y]
    out(label,TestClient(app).get('/').json())
log=[]
def child(q:int): log.append('child'); return q
def parent(c=Depends(child)): log.append('parent'); return c+1
def gen():
    log.append('setup'); yield 1; log.append('cleanup')
app=FastAPI()
@app.get('/o')
def o(p=Depends(parent), g=Depends(gen)): log.append('endpoint'); return p
c=TestClient(app); r=c.get('/o?q=1'); out('order+cleanup',(r.json(),log))
r=c.get('/o?q=abc'); out('invalid param',(r.status_code,r.json()['detail'][0]['loc']))
app.dependency_overrides[child]=lambda: 10; out('override',c.get('/o').json()); app.dependency_overrides={}
async def ad(): return threading.current_thread().name
def sd(): return threading.current_thread().name
@app.get('/t')
async def t(a=Depends(ad), s=Depends(sd)): return [a,s,threading.current_thread().name]
out('threads async,sync,loop',c.get('/t').json())
def he(): raise HTTPException(418,'x')
def boom(): raise RuntimeError('b')
@app.get('/he')
def e1(a=Depends(he)): pass
@app.get('/boom')
def e2(a=Depends(boom)): pass
out('HTTPException',c.get('/he').status_code)
out('unexpected',TestClient(app,raise_server_exceptions=False).get('/boom').status_code)
def ca(b=None): return 1
def cb(a=Depends(ca)): return 1
ca.__defaults__=(Depends(cb),)
try:
    a2=FastAPI()
    @a2.get('/c')
    def cyc(x=Depends(ca)): pass
    out('cycle','registered')
except RecursionError: out('cycle','RecursionError at route registration')
except Exception as ex: out('cycle',type(ex).__name__)
class B(BaseModel): n:int
@app.post('/b')
def pb(b:B): return b
r=c.post('/b',content='{bad',headers={'content-type':'application/json'}); out('bad json',(r.status_code,r.json()['detail'][0]['type']))
@app.get('/rm',response_model=B)
def rm(): return {'n':1,'secret':2}
@app.get('/rbad',response_model=B)
def rbad(): return {'n':'z'}
@app.get('/direct',response_model=B)
def direct(): return Response('raw')
out('response filter',c.get('/rm').json())
try: c.get('/rbad')
except Exception as ex: out('bad response',type(ex).__name__)
out('direct Response',c.get('/direct').text)
ran=[]
def fail(): raise ValueError()
@app.get('/bg')
def bg(t:BackgroundTasks): t.add_task(ran.append,1); t.add_task(fail); t.add_task(ran.append,3); return 1
r=TestClient(app,raise_server_exceptions=False).get('/bg'); out('background (status,ran)',(r.status_code,ran))
a3=FastAPI()
@a3.middleware('http')
async def m(q,n): return await n(q)
a3.add_middleware(CORSMiddleware,allow_origins=['https://a.test'],allow_methods=['GET'])
s=a3.build_middleware_stack(); names=[]
while hasattr(s,'app'): names.append(type(s).__name__); s=s.app
out('middleware stack',names+[type(s).__name__])
c3=TestClient(a3)
for org in ['https://a.test','https://b.test']:
    r=c3.options('/',headers={'origin':org,'access-control-request-method':'GET'}); out('preflight '+org,(r.status_code,r.headers.get('access-control-allow-origin')))
class X(Exception): pass
a4=FastAPI()
@a4.exception_handler(X)
def hx(q,e): return Response(status_code=409)
@a4.get('/x')
def x(): raise X()
out('custom handler',TestClient(a4).get('/x').status_code)
def d1(): pass
ri=APIRouter(prefix='/in',tags=['i'])
@ri.get('/z')
def z(): pass
ro=APIRouter(prefix='/out',tags=['o'],dependencies=[Depends(d1)]); ro.include_router(ri)
a5=FastAPI(); a5.include_router(ro)
s5=a5.openapi(); out('nested router',(list(s5['paths']),s5['paths']['/out/in/z']['get']['tags'],s5['paths']['/out/in/z']['get']['operationId']))
out('schema cached',a5.openapi() is s5)
@a5.get('/late')
def late(): pass
@a5.get('/hidden',include_in_schema=False)
def hidden(): pass
out('after new route',list(a5.openapi()['paths']))
o2=OAuth2PasswordBearer(tokenUrl='t',scopes={'r':'r'}); key=APIKeyHeader(name='k')
def who(s:SecurityScopes,t=Depends(o2)): return s.scopes
a6=FastAPI()
@a6.get('/s')
def sec(a=Security(who,scopes=['r']), k=Depends(key)): return a
s6=a6.openapi(); out('security',s6['paths']['/s']['get']['security'])
out('security without token',TestClient(a6).get('/s').status_code)
@a6.post('/opt',summary='S',deprecated=True,openapi_extra={'x-a':1})
def opt(b:B|None=None): pass
op=a6.openapi()['paths']['/opt']['post']; out('metadata',(op['summary'],op['deprecated'],op['x-a'],op['requestBody'].get('required',False)))
