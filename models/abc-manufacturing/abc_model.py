import random, statistics as st, json
def model(g_fc=(0.10,)*5, margin=0.30, dep=0.05, capex=0.06, wc=0.02, tax=0.25, rev2023=1000*1.05*1.1**3):
    out=[]; r=rev2023
    for g in g_fc:
        r*=1+g; m=margin
        ebitda=m*r; d=dep*r; ebit=ebitda-d; nopat=ebit*(1-tax); f=nopat+d-capex*r-wc*r
        out.append(dict(rev=r,ebitda=ebitda,d=d,ebit=ebit,tax=ebit*tax,nopat=nopat,capex=capex*r,wc=wc*r,fcf=f))
    return out
def dcf(f,w=0.10,g=0.02,mid=False,mid_tv=False):
    n=len(f); pv=sum(x/(1+w)**(i+1-(0.5 if mid else 0)) for i,x in enumerate(f))
    tv=f[-1]*(1+g)/(w-g); pvtv=tv/(1+w)**(n-(0.5 if mid_tv else 0)); return pv,tv,pvtv,pv+pvtv
R={}
# history table
hist=[1000*1.05**(y>0)*1.1**max(0,y-1) for y in range(5)]
rows=[]
for r in hist+[x['rev'] for x in model()]:
    e=.3*r;d=.05*r;eb=e-d;t=.25*eb;n=eb-t;c=.06*r;w=.02*r
    rows.append([r,.7*r,e,d,eb,t,n,d,c,w,n+d-c-w])
R['table']=[[round(v) for v in row] for row in rows]
base=model(); f=[x['fcf'] for x in base]
R['fcf']=[round(x,1) for x in f]
pv,tv,pvtv,ev=dcf(f); R['base']=dict(pv=pv,tv=tv,pvtv=pvtv,ev=ev,tvshare=pvtv/ev)
R['pv_each']=[x/1.1**(i+1) for i,x in enumerate(f)]
R['sens']={f'{w}':{f'{g}':dcf(f,w,g)[3] for g in (0.015,0.02,0.025)} for w in (0.09,0.10,0.11)}
R['mid_flows']=dcf(f,mid=True); R['mid_both']=dcf(f,mid=True,mid_tv=True)
sc={'Downside':dict(g=0.06,m=0.27,p=0.25),'Base':dict(g=0.10,m=0.30,p=0.50),'Upside':dict(g=0.12,m=0.32,p=0.25)}
R['scen']={}
for k,v in sc.items():
    ff=[x['fcf'] for x in model(g_fc=(v['g'],)*5,margin=v['m'])]; R['scen'][k]=dict(fcf2028=ff[-1],ev=dcf(ff)[3],p=v['p'])
R['scen_pw']=sum(v['ev']*v['p'] for v in R['scen'].values())
random.seed(2026); sims=[]
for _ in range(10000):
    g=random.gauss(0.10,0.02); m=random.gauss(0.30,0.015); tg=random.uniform(0.015,0.025)
    ff=[x['fcf'] for x in model(g_fc=(g,)*5,margin=m)]; sims.append(dcf(ff,0.10,tg)[3])
sims.sort(); q=lambda p: sims[int(p*len(sims))]
R['mc']=dict(mean=st.mean(sims),median=st.median(sims),p10=q(0.10),p90=q(0.90),p05=q(0.05),p95=q(0.95),prob_below_3500=sum(s<3500 for s in sims)/len(sims),prob_above_base=sum(s>ev for s in sims)/len(sims),sd=st.pstdev(sims))
# two stage: fade 2029-2033
fade=[0.084,0.068,0.052,0.036,0.020]
ts=model(g_fc=(0.10,)*5+tuple(fade)); ft=[x['fcf'] for x in ts]
pv2,tv2,pvtv2,ev2=dcf(ft); R['two']=dict(fcf=[round(x,1) for x in ft],pv=pv2,tv=tv2,pvtv=pvtv2,ev=ev2,tvshare=pvtv2/ev2, rev2033=ts[-1]['rev'])
# ch11 alt WC: NWC 20% of revenue -> change
revs=[hist[-1]]+[x['rev'] for x in base]
R['dnwc']=[0.20*(revs[i+1]-revs[i]) for i in range(5)]
falt=[x['nopat']+x['d']-x['capex']-0.20*(revs[i+1]-revs[i]) for i,x in enumerate(base)]
R['wcalt']=dict(fcf=[round(x,1) for x in falt],ev=dcf(falt)[3])
R['bridge2024']={k:round(v,1) for k,v in base[0].items()}
R['cagr']=(hist[-1]/hist[0])**(1/4)-1
json.dump(R,open("results.json","w"),indent=1,default=float)
print(json.dumps(R,indent=1,default=lambda x: round(x,2)))
