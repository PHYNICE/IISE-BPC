# -*- coding: utf-8 -*-
"""Section 6.2 | ISG1 | separate period-bound and symmetry experiment
Run: py -3.11 ISG1_control.py
Check: py -3.11 ISG1_control.py --pilot
Options and reporting rules: py -3.11 ISG1_control.py --help
Both masters include (2-1) and (B2-3). Control uses the cheaper feasible FCFS/BinPack start and ordinary forward DP.
Enhanced retains all ISG1 accelerations (including fixed-start profiles by default).
The embedded records are input-only. No test objectives, bounds or schedules are included.
"""
GROUP=1
DEFAULT_SET='T12'
ENGINE_SHA='b93b38ae3028b4e451f03cb1624aaa2d6809e7064fa79b8ea187c23790a0deb4'
WEIGHTS_SHA='6964c7977ba5b6a542126820c0c69b1ba252da19269ddeee889b6c25dfbf1e91'
MODEL=[[15.063790694459383, 1.4047256001017958, 15.211734845023507, 2.959753233391726, 27.369366902842504, -0.2214446663781146, 4.821067210059779, -2.2987112403583443, -0.621966141171576, 1.087655698196226], [16.798324279356866, 0.37276063073135546, 17.115477657484757, 7.418867987870376, 31.916678739500153, -0.6739963009121493, 9.446206342276229, -1.7505434381489953, 2.135817022953299, 1.2210489523329795], [14.69108459216641, 1.3110622024145975, 14.357157003120026, 1.618451995357487, 3.947552077055006, 0.1793553728014295, 3.0146223499215457, -0.7988011125815392, 0.05619216799643327, 0.3711240151211243], [1.7865080288206694, 2.8143584872382984e-17, 1.6409284745784622, 0.6202635718697848, 0.2200401564130185, 0.05309405584064714, 0.6117086354578221, -3.6954046369233553, -0.9507012105789012, 1.4707877146284751], [43.80677752613925, 1.5636067143528045, 46.19794847065472, 9.440563722456824, 15.455643883494957, -1.0713878703167858, 11.521335310303398, 9.508605661821342, 8.812024185778194, -0.4323297821440494], [11.04097125274901, 0.0, 9.768711827884086, 0.8256728954291153, 27.577342637373388, 0.017268109262598648, 0.855880440383839, -1.2915473589958903, -0.5033937829451159, 0.31320295479024673], [2.9490651091905646, 0.0, 2.8229208533842054, 1.9520977087988698, 1.0103213702523612, -0.011414770729521786, 1.8910339406869816, -4.985963648708944, -1.8571282488538445, 1.3819582204004446], [18.946651186395975, 0.20804231530455736, 16.775885931908906, -0.006071023267342442, 33.541881673319814, 0.30606982017768253, 0.1969924373906721, -2.5690240347915214, -0.5415651189149844, 1.3812999283373713], [9.160178461649338, 0.0, 8.020917478821302, 0.21193325619355707, 17.623537932040705, -0.11984577269269112, -0.019162897759232356, 2.248714644910299, 0.2517834209837592, -1.4806006415258621], [8.545893828502198, 2.2290924999309428e-13, 7.9427341029113085, 2.7936739412815568, 39.93325785622125, 0.23108945188286237, 4.09325381607271, -4.770316680529444, -1.1216912667952792, 2.648070631031346], [7.9533333563728785, 0.0, 7.211499876945847, 1.2150436443158215, 10.017907428790126, 1.5747430137261091, 1.3978061174672667, -7.771697341426413, -4.865654408066357, 0.9686125861887668], [16.220501365353265, 0.2217474729859231, 17.356591767076598, 13.135173875652953, 5.943225584178125, -0.14697416053916543, 16.150986541123437, 0.9704831732199302, 5.278169223279958, 2.0639246744456528], [12.30208397967597, 0.0, 10.856688244381715, 0.721230417368045, 57.31176601527371, 0.05476116818644919, 0.731391746192363, -2.160830512140648, -1.3657879344303072, 0.7081866939428716], [17.166157335466487, 1.8435593589983563, 21.439603776125253, 10.240430287181201, 8.449950510474187, 0.3192444889463567, 15.840557080750557, -1.7287869652662926, -0.4056373474675162, 0.49621127155868006], [3.9049762953180602, 0.0, 3.446788623523809, 0.12538008405215037, 10.13930535478955, -0.4277039412670687, 0.2485344363985721, 0.25452034334210183, -0.4586508134583314, -1.0804604325711769]]
DATA_HASH='695194092b4273c164afbf9f0fd2d796b8c6e0c443268b1a25743f2d605e273f'
INPUTS=(
    'eNrVmE1v3DYQhv/LntmCM+QMh7kXRc/NzTACfhZOUyeIU8BAkP9ealfSUlppndqnBQxoDY1GI/HhO/Pq++E94OHd3ffDw2Muz4d3'
    'oA5PpeT2w6hDfvirPH07vDvoWlwqPrHlIt6RJbJac3DihbRPVicjwcVia9bsEDFrK9lXzRAk8aFl/fzv11Rart+ev3z98Mefv8OH'
    'FJ4KfHh4fPoWHlP59fnT03ML/Pg5PuSnVhMoVEZZRYqVu1eHb+Hp740zSpRXoBWAAlStbLAKSAErcApEgVeoFbZrUKFRaBWSQlbo'
    'FEpL+/g5l+0bPoZ/hoKHWn+BVlkKX4YoVhd/Lfh9e2WoDg/5U7um3X94jiHp3akOVHd3rTSF9+p4hHbE8Xj6/779OhVMx1g7nqMp'
    'hscfPAYPzzxmHjKZLvPyDlMwtVc1xNJYhekSDkccY+V4L7OowqyOUxHHl+s3C8bu/zGtG1bprkuD64c7Bd//UDOROBNJHZEhR80S'
    'fJEYvQcowYhh9GwkOqedCaHkAjFDTiyJUKSyaaGx+gRS94nEGyESX03kUBoPRQ0wmBGGafWmo5yRpAnfdYxdrbAbHk1G0rdDJ8b6'
    'XcErtqi7ZmJXTvVCS2/m+vrgqQYa3m274m51rgdd5tjhPZy2m6xi7AL0HkgzA+k7IDlYsN4bziLa2wJN+BCLiVAzYpKYA7LWJVCQ'
    'aEvDUGzSGShDaKqK+0CaGwHSvBrITkTM6vWbXiDm9fXj8pqjxvFCTHDWJrchOGYHmyMH45ZYqrTZUmk66SO0Os1Vfey1dC16ZsX5'
    'MdYvts92CT2NdqKxvZZOHnXNxtVkvcHS8IraM2pba6RKELg4l7wkTa1TUza6muCBm0gGV7xLsk+jvREa7atpdDMK26o4Ld2oIHJW'
    '0hOOtLpmRpdnFs49GFdM4LK5n+DFVeYJ9K5h+wmydUJZQeZneF+ibGzuk56bjckFN4CkGUjsgHSlEDiiqpMN1hQdvE2DLGKiUBIA'
    '2RA5xIDWIFrgDMZZiSLFOKpX5JFuBEh6NZDULe+kNzy+fxmPtm/Bvlsy3B0J/fHZzKL7rSVqobrjqDmVAFMNl1o6BU8TL+4idtpA'
    'upth8QqOU8GwM+9uCSTPPHLH49CsU0NQRwqt/yZpbIIHPfTiVG2N1VJs42UbJclrky0SJYc6URWfkPZ55Bvhkd/QrkcrYS6sBK2U'
    'yS1QuK42NDye79KeyZJLh0LTkGc2FHQl0TwRhqthd92BT9IPx1geaTTXJlh/VczNBYxuhtH1s6MJWgO5pJmdBNFJOBVgiTonLehi'
    'SM1gIxiOmYLNATQbymyboWmn9mF0NwKje4O9Rn2a4c+DG+4QxjMKy+XcQoGGpH7RUu3KInAfOpbAqxLoov2O4+ugo8u9I1vWWkZu'
    'tybds5HxxwdbmjTZMD9LGGWGsTcyuXVjW7Wu2nmLXmMopkSXkyXXOnJuBgec9TVbp5vpBqy+OiZu4RiS1fswyo3AKK+GUToSYBKQ'
    'i28cZjGKwc/2vkltZJXXXE54/metzPgpYOnD13b5sq+/nNif5xC7Y+nsBZB+AtL0XkY3ObRoAgq1k5mjSZVTBWrTpA/Fh9BMtfVM'
    'NcRaGqSuWs0adETtKV9RR38jQPq3eBk3WY7tEX7JgoyMbTuOxbfHUZxeGsX+Hzay8fWG9/bPuYhzYnd1zoTNQYR2Z8d2h4nI3sxI'
    'EcYmjdE02eMqpU2IHqTEYimAK5jFxNa2gbmm3EQyNrEsoCUh1+ivfQ7Xt/I9XL/l8+PFsl2VvaOgwuivr35f5vVQKDsu+NyyzYVf'
    '503v03v88x6iy3p5Yt2srNra4rtpu73sZu5//AemrVul'
)
import argparse, csv, hashlib, heapq, json, math, random, sys, time, platform
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass, replace, asdict
from itertools import product, count
from pathlib import Path
from statistics import mean
try:
    import gurobipy as gp
    from gurobipy import GRB, quicksum as qs
except ImportError:
    gp = None  # Policy-only evaluation and report recovery do not require Gurobi.
import numpy as np
import io, os, base64, zlib, zipfile, traceback, socket, datetime, re
from itertools import permutations
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def finite(x):
    return float(x) if x is not None and math.isfinite(x) and abs(x)<1e90 else None



ROOT = Path(__file__).resolve().parent

EPS = 1e-7
INF = float('inf')
clock = time.perf_counter
ACTIONS = tuple(product((10,20,30,40,50),(1,2,3)))

ENV = None

def solver():
    global ENV
    if ENV is None:
        ENV = gp.Env(empty=True)
        ENV.setParam("OutputFlag", 0)
        ENV.start()
    m = gp.Model(env=ENV)
    m.Params.Threads = 1
    m.Params.Seed = 0
    m.Params.MIPGap = m.Params.MIPGapAbs = 0
    m.Params.FeasibilityTol = m.Params.OptimalityTol = m.Params.IntFeasTol = 1e-9
    m.Params.DualReductions = 0
    return m

def dump(file, obj):
    file=Path(file)
    file.parent.mkdir(parents=True,exist_ok=True)
    tmp=file.with_suffix(file.suffix+'.tmp')
    tmp.write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=1,
                              default=lambda x:x.tolist()),encoding="utf-8")
    tmp.replace(file)

@dataclass(frozen=True)
class Task:
    s:int
    p:int
    r:int
    K:tuple

@dataclass(frozen=True)
class Job:
    tasks:tuple
    due:int
    delay:float
    move:float

@dataclass(frozen=True)
class Instance:
    name:str
    T:int
    cap:tuple
    idle:float
    jobs:tuple

    def __post_init__(self):
        if self.T<1 or not self.jobs or not self.cap or min(self.cap)<=0 or self.idle<0:
            raise ValueError(self.name)
        for job in self.jobs:
            if not job.tasks or min(job.move,job.delay)<0 or job.due!=int(job.due):raise ValueError(job)
            for a in job.tasks:
                if min(a.r,a.s,a.p)<1 or any(k<0 or k>=len(self.cap) or self.cap[k]<a.p for k in a.K):
                    raise ValueError(a)

    @property
    def work(self):
        return sum(a.s*a.p for job in self.jobs for a in job.tasks)

def windows(J,T):
    lo=[]; hi=[]; t=1
    for a in J.tasks:
        lo.append(max(a.r,t));t=lo[-1]+a.s
    t=T+1
    for a in reversed(J.tasks):
        t-=a.s;hi.append(t)
    return tuple(zip(lo,reversed(hi)))

def check(I,paths,expected=None,nomig=False):
    """Independent primal audit. A segment is (node, first period)."""
    if len(paths)!=len(I.jobs):raise ValueError('missing job')
    loads=Counter();mv=late=nm=mj=0
    for J,path in zip(I.jobs,paths):
        if len(path)!=len(J.tasks):raise ValueError('incomplete path')
        prev=-1;end=0;moved=0
        for a,(k,s) in zip(J.tasks,path):
            if k not in a.K or s!=int(s) or s<max(a.r,end+1) or s+a.s-1>I.T:raise ValueError((I.name,a,path))
            if prev>=0 and k!=prev:
                if nomig:raise ValueError('migration in M-G')
                moved=1;nm+=1;mv+=J.move
            prev=k;end=s+a.s-1
            for t in range(s,end+1):
                loads[k,t]+=a.p
                if loads[k,t]>I.cap[k]:raise ValueError(('overload',k,t))
        mj+=moved
        late+=max(0,end-J.due)*J.delay
    active=sum(I.cap[k] for k,t in loads)
    waste=active-sum(loads.values())
    z=I.idle*waste+mv+late
    if expected is not None and abs(expected-z)>1e-5:raise ValueError(('objective',z,expected))
    return dict(z=z,idle=I.idle*waste,delay=late,migration=mv,moves=nm,moved_jobs=mj,
                migration_rate=mj/len(paths),idle_rate=waste/active,active_slots=len(loads))

def first_fit(I):
    """FCFS best fit. Reserve an entire job on one node without rescheduling."""
    load=Counter();res=[None]*len(I.jobs)
    for j in sorted(range(len(I.jobs)),key=lambda j:(I.jobs[j].tasks[0].r,j)):
        J=I.jobs[j];best=None
        for k,b in enumerate(I.cap):
            if any(k not in a.K for a in J.tasks):continue
            rem=0;t=1;path=[]
            for a in J.tasks:
                t=max(t,a.r)
                while t+a.s-1<=I.T and any(load[k,u]+a.p>b for u in range(t,t+a.s)):t+=1
                if t+a.s-1>I.T:break
                path.append((k,t))
                rem+=sum(b-load[k,u]-a.p for u in range(t,t+a.s));t+=a.s
            else:
                option=(t,rem,k,tuple(path))
                if best is None or option<best:best=option
        if best is None:return None
        res[j]=best[-1]
        for a,(k,s) in zip(J.tasks,res[j]):
            for u in range(s,s+a.s):load[k,u]+=a.p
    return tuple(res)


def compact(I,limit,logfile):
    """Independent M1 using (1-2)..(1-14); M-G enforces common assignment."""
    start=clock()
    nomig=False
    tighten=True
    period_cuts=True
    auto_cuts=-1
    warm=initial_primal(I) if GROUP!=1 else None
    with solver() as m:
        m.Params.LogToConsole=0
        m.Params.OutputFlag=1
        m.Params.LogFile=str(logfile)
        if auto_cuts not in (-1,0):raise ValueError('expected automatic or off')
        if auto_cuts==0:m.Params.Cuts=0
        B=GRB.BINARY;Z=GRB.INTEGER
        T=range(1,I.T+1);K=range(len(I.cap));M2=I.T-min(a.s for J in I.jobs for a in J.tasks)
        y={(k,t):m.addVar(vtype=B,obj=I.idle*I.cap[k]) for k in K for t in T}
        loads=defaultdict(gp.LinExpr)
        rec=[]
        for J in I.jobs:
            E={t:m.addVar(vtype=B,obj=J.move) for t in T}
            rho=m.addVar(vtype=Z,obj=J.delay)
            prev=None;end=None;group=[]
            for a in J.tasks:
                x={k:m.addVar(vtype=B) for k in a.K}
                b={(k,t):m.addVar(vtype=B,obj=-I.idle*a.p) for k in a.K for t in T}
                u=m.addVar(vtype=Z,lb=1,ub=I.T);v=m.addVar(vtype=Z,lb=1,ub=I.T)
                m.addConstr(qs(x.values())==1)
                m.addConstr(qs(b.values())==a.s)
                m.addConstr(u>=a.r)
                m.addConstr(rho>=v-J.due)
                for t in T:m.addConstr(qs(b[k,t] for k in a.K)<=1)
                for (k,t),z in b.items():
                    loads[k,t].add(z,a.p)
                    m.addConstr(z<=x[k]);m.addConstr(v>=t*z)
                    m.addConstr(t>=u-M2*(1-z));m.addConstr(t<=u+a.s-1+M2*(1-z))
                if end is not None:
                    m.addConstr(u>=end+1)
                    for k in prev:
                        if nomig:m.addConstr(prev[k]==x.get(k,0))
                        for t in range(2,I.T+1):
                            m.addConstr(E[t]>=prev[k]+qs(b[h,t] for h in a.K if h!=k)
                                        -qs(b[h,t-1] for h in a.K)-1)
                group.append((u,x));prev=x;end=v
            rec.append(group)
        for (k,t),g in y.items():m.addConstr(loads[k,t]<=I.cap[k]*g)
        if tighten:
            for J,G in zip(I.jobs,rec):
                for (u,x),(lo,hi) in zip(G,windows(J,I.T)):
                    m.addConstr(u>=lo)
                    m.addConstr(u<=hi)
            if period_cuts:
                for t,b in enumerate(period_min(I),1):
                    if b:m.addConstr(qs(y[k,t] for k in K)>=b)
            # Lexicographic first use of identical nodes.
            rows=sorted([(-a.p,-a.s,j,i,rec[j][i][1]) for j,J in enumerate(I.jobs) for i,a in enumerate(J.tasks)])
            groups=defaultdict(list)
            for k in K:groups[I.cap[k],tuple(k in x for *_,x in rows)].append(k)
            for group in groups.values():
                for k,h in zip(group,group[1:]):
                    prev=gp.LinExpr()
                    for *_,x in rows:
                        if h in x:
                            m.addConstr(x[h]<=prev)
                            prev+=x[k]
        # The warm start is generated locally. Relabel by first use in the
        # lexicographic symmetry constraints, then let M1 complete the start.
        if warm:
            order={}
            for _,_,j,i,_ in rows:
                k=warm[j][i][0]
                order.setdefault(k,len(order))
            if len(set(I.cap))!=1: raise ValueError('Warm start expects homogeneous nodes')
            for group,path in zip(rec,warm):
                for (u,x),(k,s) in zip(group,path):
                    u.Start=s
                    for h,v in x.items():v.Start=int(h==order[k])
        m.update()
        build=clock()-start
        m.Params.TimeLimit=max(0.,limit-build)
        m.optimize()
        if m.Status==GRB.INTERRUPTED:raise KeyboardInterrupt
        status={GRB.OPTIMAL:'OPTIMAL',GRB.INFEASIBLE:'INFEASIBLE',GRB.TIME_LIMIT:'TIME_LIMIT',
                GRB.SUBOPTIMAL:'SUBOPTIMAL',GRB.NUMERIC:'NUMERIC',
                GRB.INF_OR_UNBD:'INF_OR_UNBD',GRB.UNBOUNDED:'UNBOUNDED',
                GRB.NODE_LIMIT:'NODE_LIMIT'}.get(m.Status,'STATUS_'+str(m.Status))
        def attr(key):
            try:return finite(m.getAttr(key))
            except (AttributeError,gp.GurobiError):return None
        result=dict(status=status,solver_status=m.Status,nodes=int(m.NodeCount),build=build,solve=m.Runtime,
                    variables=m.NumVars,rows=m.NumConstrs,solcount=m.SolCount,work=attr('Work'),
                    lb=attr('ObjBound'),raw_bound=attr('ObjBoundC'),gap=None,initial_ub=check(I,warm)['z'] if warm else None)
        if m.SolCount:
            paths=[[(next(k for k in x if x[k].X>.5),round(u.X)) for u,x in g] for g in rec]
            raw=attr('ObjVal')
            if raw is None:raise ArithmeticError('No finite incumbent')
            cert=check(I,paths)
            # ObjVal may include unnecessarily active nodes or redundant
            # migration indicators at a time limit. Never replace it by repricing.
            if cert['z']>raw+1e-4:raise ArithmeticError(('invalid M1 solution',raw,cert['z']))
            if status=='OPTIMAL' and abs(cert['z']-raw)>1e-4:raise ArithmeticError('M1 reprice failure')
            result.update(cert)
            result.update(z=raw,schedule_cost=cert['z'],gap=attr('MIPGap'),paths=paths,
                          solver_slack=raw-cert['z'],max_violation=attr('MaxVio'))
        if status=='OPTIMAL' and (result['lb'] is None or abs(result['z']-result['lb'])>1e-4):
            raise ArithmeticError('M1 open gap')
        return result



# A plan is a tuple of task placements, not just an aggregate load profile.
# Restrictions are immutable (kind, job, task, node, threshold, right_child).
def fits(rule,k,s,a):
    kind,j,i,h,t,right=rule
    if kind=='start': return (s>t)==right
    if kind=='assign':return (k==h)==right
    if kind=='period':return (k==h and s<=t<s+a.s)==right
    if kind=='interval':return (k==h and s<=t)==right
    raise ValueError(rule)

def control_counts(I):
    """ISG1 only. Every job occupies consecutive periods until the horizon.
    Calculate demand for the activation rows without narrowing pricing times.
    """
    demand=[0]*I.T
    for J in I.jobs:
        t=J.tasks[0].r
        if t+sum(a.s for a in J.tasks)-1!=I.T:
            raise ValueError('Control requires fixed starts without waiting')
        for a in J.tasks:
            if t<a.r:raise ValueError('Infeasible release under fixed starts')
            for u in range(t,t+a.s):demand[u-1]+=a.p
            t+=a.s
    b=I.cap[0]
    return tuple((x+b-1)//b for x in demand)

def symmetry(I,plan,stats):
    """Reduce equivalent node labels using the independently constructed UB.

    If q[t] is the minimum implied by demand, an incumbent allows at most
    floor((UB - floor_cost)/(b*idle)) active slots beyond sum(q). Thus no
    better solution needs more than max(q) plus this surplus simultaneously.
    Color maximal consecutive active runs in order of start. At most that
    many labels are needed. Since tasks within a job have no gaps, every
    original same-node transition retains its label, and simultaneous runs
    receive distinct labels. A migration can disappear, never be introduced.
    Finally renumber globally in first-use order under a fixed task ranking.
    This guarantees that task of zero-based rank r has node index <= r.
    """
    q=control_counts(I)
    b=I.cap[0];K=len(I.cap)
    if (len(set(I.cap))!=1 or any(tuple(a.K)!=tuple(range(K)) for J in I.jobs for a in J.tasks)
        or I.idle<=0 or any(type(z)!=int for z in [b,I.idle,*[J.move for J in I.jobs],*[J.delay for J in I.jobs]])):
        raise ValueError('Control requires identical interchangeable nodes and integer costs')
    floor_cost=I.idle*(b*sum(q)-I.work)+sum(J.delay*max(0,I.T-J.due) for J in I.jobs)
    order=sorted((-a.p,-a.s,j,i) for j,J in enumerate(I.jobs) for i,a in enumerate(J.tasks))
    ranks={(j,i):r for r,(_,_,j,i) in enumerate(order)}
    width=K
    if plan is not None:
        ub=check(I,plan)['z']
        if ub<floor_cost:raise ArithmeticError('Invalid period floor')
        extra=(ub-floor_cost)//(I.idle*b)
        labels={}
        for _,_,j,i in order:labels.setdefault(plan[j][i][0],len(labels))
        # Retain enough nodes for the very same seed, up to a global permutation.
        width=min(K,max(max(q)+extra,len(labels)))
        plan=tuple(tuple((labels[k],t) for k,t in row) for row in plan)
        stats['surplus_limit']=extra
    ids=tuple(range(width))
    jobs=tuple(replace(J,tasks=tuple(replace(a,K=ids[:ranks[j,i]+1]) for i,a in enumerate(J.tasks)))
               for j,J in enumerate(I.jobs))
    reduced=replace(I,jobs=jobs,cap=I.cap[:width])
    if plan is not None:check(reduced,plan,ub)
    stats.update({'period_floor':floor_cost,'node_labels':width,'original_labels':K})
    return reduced,plan

def basic_domains(I,history=()):
    """Release, horizon, ranked node eligibility and explicit branching decisions.

    No propagation or compulsory-load tests. Activation branches fix gamma in
    the master. Processing branches apply to both inherited and new columns.
    Empty domains are handled by feasibility pricing, just like other failures
    to construct a feasible restricted master.
    """
    fixes={};rules=defaultdict(list)
    for r in history:
        kind,j,i,k,t,bit=r
        if kind=='active':
            if (k,t) in fixes and fixes[k,t]!=bit:
                raise ArithmeticError('contradictory activation branches')
            fixes[k,t]=bit
        elif kind=='period':
            rules[j,i].append(r)
        else:
            raise ValueError('Control permits only period and activation branches')
    opts=[]
    for j,J in enumerate(I.jobs):
        rows=[]
        for i,a in enumerate(J.tasks):
            rs=rules[j,i]
            rows.append([(k,s) for k in a.K for s in range(a.r,I.T-a.s+2)
                         if all(fits(r,k,s,a) for r in rs)])
        opts.append(rows)
    # A positive processing branch fixes the node of an entire task.
    # Its known occupied slots require gamma=1. An explicit gamma=0
    # remains in place so that ordinary feasibility pricing handles a conflict.
    assigned={(j,i):k for kind,j,i,k,t,bit in history if kind=='period' and bit==1}
    for j,J in enumerate(I.jobs):
        t=J.tasks[0].r
        for i,a in enumerate(J.tasks):
            k=assigned.get((j,i),a.K[0] if len(a.K)==1 else None)
            if k is not None:
                for u in range(t,t+a.s):fixes.setdefault((k,u),1)
            t+=a.s
    return opts,fixes

def domains(I,history=()):
    fixes={}; rules=defaultdict(list)
    for r in history:
        kind,j,i,k,t,bit=r
        if kind=='active':
            if (k,t) in fixes and fixes[k,t]!=bit:return None,None
            fixes[k,t]=bit
        else:rules[j,i].append(r)
    opts=[]
    for j,J in enumerate(I.jobs):
        opt=[]
        for i,(a,(lo,hi)) in enumerate(zip(J.tasks,windows(J,I.T))):
            rs=rules[j,i]
            # A fixed-zero activation excludes positive processing. This
            # tightening is also enforced in inherited columns and Phase I.
            opt.append([(k,s) for k in a.K for s in range(lo,hi+1)
                        if all(fits(r,k,s,a) for r in rs) and
                        (not fixes or all(fixes.get((k,t),1) for t in range(s,s+a.s)))])
        # Forward and backward propagation, including inherited start bounds.
        last=0
        for i,a in enumerate(J.tasks):
            opt[i]=[(k,s) for k,s in opt[i] if s>last]
            if not opt[i]:return None,None
            last=min(s for k,s in opt[i])+a.s-1
        last=I.T+1
        for i in reversed(range(len(opt))):
            opt[i]=[(k,s) for k,s in opt[i] if s+J.tasks[i].s<=last]
            if not opt[i]:return None,None
            last=max(s for k,s in opt[i])
        opts.append(opt)
    return opts,fixes

def conflict(I,opts):
    # Only the intersection of all allowed placements is compulsory.
    used=Counter()
    for J,row in zip(I.jobs,opts):
        for a,choices in zip(J.tasks,row):
            if len({k for k,s in choices})>1:continue
            k=choices[0][0]
            for t in range(max(s for _,s in choices),min(s for _,s in choices)+a.s):
                used[k,t]+=a.p
                if used[k,t]>I.cap[k]:return True
    return False

def costs(I,j,path):
    J=I.jobs[j]
    moves=sum(p[0]!=q[0] for p,q in zip(path,path[1:]))
    end=path[-1][1]+J.tasks[-1].s-1
    slots=tuple(((k,t),a.p) for a,(k,s) in zip(J.tasks,path) for t in range(s,s+a.s))
    return J.move*moves+J.delay*max(0,end-J.due)-I.idle*sum(p for _,p in slots),slots

def coefficients(I,j,options,pi,phase):
    J=I.jobs[j];n=len(J.tasks)
    # pi[k,t-1] is nonpositive for load <= b*gamma.
    c=[]
    for i,(a,row) in enumerate(zip(J.tasks,options)):
        vals={}
        for k,s in row:
            end=s+a.s-1
            val=-a.p*sum(pi[k][s-1:end])
            if not phase:
                val-=I.idle*a.p*a.s
                if i==n-1:val+=max(0,end-J.due)*J.delay
            vals[k,s]=val
        c.append(vals)
    return c, (0 if phase else J.move)

def basic_dp(J,c,mv,alpha):
    """Bellman recursion on (task index, node, exact completion period).

    Keep a shortest prefix for each identical state. All completion periods
    survive, even if an earlier state is cheaper. No backward labels,
    dominance across periods, binary search, or look-ahead time bounds.
    """
    layer={(None,0):(-alpha,())}
    for task,row in zip(J.tasks,c):
        nxt={}
        for (k,s),v in row.items():
            value=INF
            for (h,end),(z,path) in layer.items():
                if end>=s:continue
                cand=z+v+(mv if h is not None and h!=k else 0)
                if cand<value:value,prefix=cand,path
            if value<INF:
                nxt[k,s+task.s-1]=(value,prefix+((k,s),))
        layer=nxt
    yield from layer.values()

def labels(J,c,mv,alpha,forward=True):
    """Exact forward DP or two bounded label extensions. Same boundary
    task/node and no worse time AND cost are required for dominance."""
    n=len(c)
    if n==1:
        for x,v in c[0].items():yield v-alpha,(x,)
        return
    mid=n//2
    def extend(order,rev):
        pool=[(10**12 if rev else 0,None,0 if rev else -alpha,())]
        for i in order:
            duration=J.tasks[i].s
            best={}
            for (k,s),v in c[i].items():
                end=s+duration-1
                value=INF
                for boundary,h,z,path in pool:
                    if (end>=boundary if rev else s<=boundary):continue
                    rc=z+v+(mv if h is not None and k!=h else 0)
                    if rc<value:value,old=rc,path
                if value<INF:
                    p=((k,s),)+old if rev else old+((k,s),)
                    best[k,s if rev else end]=(value,p)
            pool=[];low={}
            for (k,t),(v,path) in sorted(best.items(),key=lambda x:(x[0][0],-x[0][1] if rev else x[0][1])):
                if v<low.get(k,INF):
                    low[k]=v;pool.append((t,k,v,path))
        return pool
    if forward:
        for _,_,v,p in extend(range(n),False):yield v,p
    else:
        back=sorted(extend(range(n-1,mid-1,-1),True))
        keys=[x[0] for x in back]
        for end,k,v,p in extend(range(mid),False):
            for ix in range(bisect_left(keys,end+1),len(back)):
                _,h,w,q=back[ix]
                yield v+w+mv*(k!=h),p+q

class Limit(Exception):
    pass

def optimize(m,deadline):
    left=deadline-clock()
    if left<=0:raise Limit
    if math.isfinite(left):m.Params.TimeLimit=left
    m.optimize()
    if m.Status==GRB.INTERRUPTED:raise KeyboardInterrupt
    if m.Status==GRB.TIME_LIMIT:raise Limit
    if m.Status not in (GRB.OPTIMAL,GRB.INFEASIBLE):
        raise ArithmeticError(f'Uncertified solver status {m.Status}')

def mip_price(J,c,mv,alpha,deadline):
    """Exact independent pricing by placement binaries and migration arcs."""
    with solver() as m:
        z=[{x:m.addVar(vtype='B',obj=v) for x,v in row.items()} for row in c]
        for i,row in enumerate(z):
            m.addConstr(qs(row.values())==1)
            if i:
                m.addConstr(qs(s*x for (k,s),x in row.items())>=
                            qs((s+J.tasks[i-1].s)*x for (k,s),x in z[i-1].items()))
                change=m.addVar(vtype='B',obj=mv)
                for h in J.tasks[i-1].K:
                    m.addConstr(change>=qs(x for (k,s),x in z[i-1].items() if k==h)
                                -qs(x for (k,s),x in row.items() if k==h))
        optimize(m,deadline)
        if m.Status==GRB.OPTIMAL:
            yield m.ObjVal-alpha,tuple(next(x for x,v in row.items() if v.X>.5) for row in z)

def pricing(I,opts,dual,phase,seen,cap,method,deadline,stats):
    found=[]; minima=[];pi=dual[len(I.jobs):].reshape(len(I.cap),I.T).tolist()
    for j,J in enumerate(I.jobs):
        if clock()>=deadline:raise Limit
        c,mv=coefficients(I,j,opts[j],pi,phase)
        if method=='mip':stream=mip_price(J,c,mv,dual[j],deadline)
        elif method=='dp':stream=basic_dp(J,c,mv,dual[j])
        elif method=='bi':stream=labels(J,c,mv,dual[j],forward=False)
        else:raise ValueError(method)
        best=INF
        stats['pp']+=1
        for idx,(v,p) in enumerate(stream):
            if not idx%512 and clock()>=deadline:raise Limit
            best=min(v,best)
            if v>=-EPS:continue
            key=(j,p)
            if key in seen:raise ArithmeticError(('negative RMP column',key,v))
            val,slots=costs(I,j,p)
            cover=sum(pi[k][t-1]*a for (k,t),a in slots)
            if abs(v-((0 if phase else val)-dual[j]-cover))>1e-6:raise ArithmeticError('pricing discrepancy')
            found.append((j,p,float(v),float(cover)))
            if len(found)>=cap:
                stats['early']+=1
                return found,None
        minima.append(best)
    stats['scans']+=1
    return found,minima

def rank(I,pool,x,rule):
    # Ties retain generation order. Diversity is recomputed after each pick.
    if x==INF or (len(pool)<=x and rule==0):return list(pool)
    if rule==1:return sorted(pool,key=lambda e:e[2])[:x]
    if rule==2:return sorted(pool,key=lambda e:-e[3])[:x]
    if rule!=3:raise ValueError(rule)
    left=dict.fromkeys(range(len(pool)),0);ans=[]
    for _ in range(min(x,len(pool))):
        i=min(left,key=left.get);left.pop(i)
        j,p,_,_=pool[i];ans.append(pool[i])
        for ix in left:
            h,q,_,_=pool[ix]
            if j==h:
                left[ix]+=sum(max(0,a.s-abs(s-t)) for a,(k,s),(l,t) in zip(I.jobs[j].tasks,p,q) if k==l)
    return ans

def state(obj,n,d,dual,prev,scale):
    f=np.zeros(10);f[:5]=(obj/scale,0,n/(1+n),d/(1+d),dual.std()/scale)
    if prev is not None:
        o,old,rc=prev
        f[1]=(o-obj)/scale
        den=np.linalg.norm(dual)+np.linalg.norm(old)
        if den:f[5]=np.linalg.norm(dual-old)/den
        if len(rc):f[6:]=[len(rc)/(1+len(rc)),min(rc)/scale,np.mean(rc)/scale,np.std(rc)/scale]
    return f

@dataclass(frozen=True)
class Mode:
    policy:str='iql'
    pricing:str='bi'
    branch:str='interval'
    pruning:bool=True
    cut:bool=True
    aggregate:bool=True
    period:bool=False

# Both variants include the rounded activation cut (2-1) and the redundant
# aggregate row (B2-3) of Appendix B.2. Only Control adds the period bounds below.
CONTROL=Mode(policy='fixed20',pricing='dp',branch='step',pruning=False,
           cut=True,aggregate=True,period=True)
ENHANCED=Mode(policy='iql',pricing='bi',branch='interval',pruning=True,
              cut=True,aggregate=True,period=False)

def seed_paths(I):
    paths=initial_primal(I)
    if paths:return list(enumerate(paths)),paths
    partial=[]
    for j,J in enumerate(I.jobs):
        w=windows(J,I.T)
        if all(l<=h and a.K for (l,h),a in zip(w,J.tasks)):
            partial.append((j,tuple((a.K[j%len(a.K)],l) for a,(l,h) in zip(J.tasks,w))))
    return partial,None

def period_min(I):
    # Only compulsory slots enter this optional, integer-valid inequality.
    need=[0]*I.T
    for J in I.jobs:
        for a,(lo,hi) in zip(J.tasks,windows(J,I.T)):
            for t in range(max(hi,1),min(I.T+1,lo+a.s)):need[t-1]+=a.p
    return [math.ceil(x/max(I.cap)) for x in need]

def master(I,opts,fixes,initial,mode,W,deadline,stats,record=None,rng=None,events=None,profile=None):
    """Solve a single node LP to pricing certification, with a fresh CG state."""
    basic=mode==CONTROL
    if basic and (W is not None or profile is not None or record is not None):
        raise ValueError('Control does not accept IQL, training, or profile inputs')
    nj=len(I.jobs)
    with solver() as m:
        m.Params.Method=1
        m.Params.Presolve=0
        gamma={};load=[];dummy=[];ordinary=[];extra=[]
        job=[m.addConstr(gp.LinExpr()==1) for _ in I.jobs]
        for k,b in enumerate(I.cap):
            for t in range(1,I.T+1):
                g=m.addVar(lb=fixes.get((k,t),0),ub=fixes.get((k,t),1),obj=b*I.idle)
                gamma[k,t]=g;ordinary.append((g,b*I.idle))
                load.append(m.addConstr(-b*g<=0))
        if mode.aggregate:extra.append(m.addConstr(qs(I.cap[k]*g for (k,t),g in gamma.items())>=I.work))
        if mode.cut:extra.append(m.addConstr(qs(gamma.values())>=math.ceil(I.work/max(I.cap))))
        if profile is not None:
            # Fixed-profile calls supply a complete feasible set of seed plans.
            for t,r in enumerate(profile,1):
                m.addConstr(qs(gamma[k,t] for k in range(len(I.cap)))==r)
        elif mode.period:
            for t,r in enumerate(control_counts(I) if basic else period_min(I),1):
                if r:extra.append(m.addConstr(qs(gamma[k,t] for k in range(len(I.cap)))>=r))
        cols={};phase=False
        def insert(j,p):
            key=(j,p)
            if key in cols:return
            val,slots=costs(I,j,p)
            col=gp.Column([1]+[a for kt,a in slots],[job[j]]+[load[k*I.T+t-1] for (k,t),a in slots])
            v=m.addVar(obj=0 if phase else val,column=col)
            cols[key]=v;ordinary.append((v,val))
        for j,p in initial:
            if all(x in row for x,row in zip(p,opts[j])):insert(j,p)
        prev=pending=None;d=0
        while True:
            optimize(m,deadline)
            if m.Status==GRB.INFEASIBLE:
                if phase or dummy:raise ArithmeticError('failed feasibility restoration')
                phase=True
                for v,_ in ordinary:v.Obj=0
                # Omitting jobs makes each load row feasible; only equality
                # deficits and the separate capacity lower bounds need slacks.
                dummy=[m.addVar(obj=1,column=gp.Column([1],[r])) for r in job+extra]
                continue
            value=m.ObjVal
            if phase and value<=1e-9:
                for v in dummy:v.UB=0
                for v,c in ordinary:v.Obj=c
                phase=False
                continue
            dual=np.array(m.getAttr('Pi',job+load))
            if phase:
                stats['phase1']+=1
                cand,mins=pricing(I,opts,dual,True,cols,INF if basic else 50,mode.pricing,deadline,stats)
                if not cand:
                    if mins is None or len(mins)!=nj:raise ArithmeticError('incomplete Phase I scan')
                    if value+sum(min(0,v) for v in mins)<=1e-8:raise ArithmeticError('Phase I inconclusive')
                    stats['phase1_proofs']+=1
                    return None
                if basic:cand=sorted(cand,key=lambda e:e[2])[:20]
                for j,p,_,_ in cand:insert(j,p)
                continue
            if d==0:scale=abs(value) or 1.
            s=None if basic else state(value,len(cols),d,dual,prev,scale)
            pol=mode.policy
            if pol=='behavior':
                action=rng.integers(15) if hasattr(rng,'integers') else rng(s,d)
            elif pol in ('iql','explicit'):
                if W is None or W.shape!=(15,10) or not np.isfinite(W).all():raise ValueError("Need a finite 15 x 10 model")
                action=int(np.argmax(W@s))
                stats['iql_calls']+=1
            else:action=None
            if action is not None:
                x,rule=ACTIONS[action];limit=x+20
            elif pol in ('one','fixed20','all'):
                x={'one':1,'fixed20':20,'all':INF}[pol];rule=1;limit=INF
            else:raise ValueError(pol)
            stats['cg']+=1;stats['sizes']+=len(cols)
            pool,mins=pricing(I,opts,dual,False,cols,limit,mode.pricing,deadline,stats)
            if profile is not None:
                stats['max_pool']=max(stats['max_pool'],len(pool))
                stats['above20']+=int(len(pool)>20)
            if pending is not None:
                ps,pa,po=pending
                record.append((ps,pa,(po-value)/scale,s,not pool,po,value,scale))
            if events is not None:
                events.append(dict(node=stats['nodes'],d=d,state=None if basic else s.tolist(),rmp=value,columns=len(cols),
                                   action=int(action)+1 if action is not None else None,
                                   candidates=len(pool),minimum_rc=mins if not pool else None))
            if not pool:
                # Decreasing each assignment dual by its possible pricing
                # violation gives a conservative lower bound at LP tolerance.
                if mins is None or len(mins)!=nj or not all(map(math.isfinite,mins)):
                    raise ArithmeticError('incomplete certification')
                lb=value+sum(min(0,v) for v in mins)
                stats['certificates']+=1
                stats['worst_rc']=min(stats['worst_rc'],min(mins))
                return lb,value,[(j,p,v.X) for (j,p),v in cols.items() if v.X>1e-10],{kt:g.X for kt,g in gamma.items()},tuple(cols)
            if record is not None:pending=(s,action,value)
            if basic:
                # Price every job and take up to 20 most negative reduced costs.
                chosen=sorted(pool,key=lambda e:e[2])[:20]
            else:
                prev=(value,dual,[v for _,_,v,_ in pool])
                chosen=rank(I,pool,x,rule)
            if not chosen:raise ArithmeticError("empty selection from nonempty pool")
            if events is not None:events[-1]['added']=len(chosen)
            for j,p,_,_ in chosen:insert(j,p)
            d+=1


def branch_rule(I,support,y,strategy):
    beta=Counter();assign=Counter();starts=Counter()
    for j,p,w in support:
        for i,(k,s) in enumerate(p):
            assign[j,i,k]+=w;starts[j,i]+=s*w
            for t in range(s,s+I.jobs[j].tasks[i].s):beta[j,i,k,t]+=w
    def frac(x):return EPS<x<1-EPS
    if strategy=='interval':
        trials=[]
        for (j,i,k),v in assign.items():
            if v<=EPS:continue
            a=I.jobs[j].tasks[i]
            m=math.floor(sum(t*beta[j,i,k,t] for t in range(a.r,I.T+1))/(a.s*v)+1e-9)
            part=sum(beta[j,i,k,t] for t in range(a.r,m+1))
            if frac(part):trials.append((abs(.5-part),('interval',j,i,k,m)))
        if trials:return min(trials)[1]
    elif strategy=='hierarchical':
        trials=[(abs(.5-w),('assign',j,i,k,0)) for (j,i,k),w in assign.items() if frac(w)]
        if trials:return min(trials)[1]
        trials=[(abs(.5-w%1),('start',j,i,-1,math.floor(w))) for (j,i),w in starts.items() if frac(w%1)]
        if trials:return min(trials)[1]
    elif strategy!='step':raise ValueError(strategy)
    trials=[(abs(.5-w),('period',*kt)) for kt,w in beta.items() if frac(w)]
    if trials:return min(trials)[1]
    trials=[(abs(.5-w),('active',-1,-1,k,t)) for (k,t),w in y.items() if frac(w)]
    return min(trials)[1] if trials else None

def bpc(I,mode,W=None,seconds=3600,node_limit=None,events=None,trace=None):
    """Best-bound tree. An interrupted node stays on the frontier.
    No result from a reference solver enters this procedure."""
    start=clock();deadline=start+seconds
    stats=Counter(nodes=0,cg=0,iql_calls=0,pruned=0,certificates=0,early=0)
    basic=mode==CONTROL
    if basic:
        if W is not None:raise ValueError('Control does not use a learned model')
        # No reference solver or saved schedule. Each rule is constructed
        # afresh within the same time budget. A tie retains the FCFS start.
        candidates=[]
        for name,fn in (('FCFS',first_fit),('BinPack',binpack)):
            if clock()>=deadline:break
            plan=fn(I)
            if plan is not None:
                score=check(I,plan)['z']
                stats['seed_'+name]=score
                candidates.append((score,name,plan))
        if candidates:
            _,winner,best=min(candidates,key=lambda x:x[0])
            stats['seed_source']=winner
        else:
            best=None
            stats['seed_source']='Phase I'
        stats['seed_seconds']=clock()-start
        I,best=symmetry(I,best,stats)
        initial=tuple(enumerate(best)) if best else ()
    else:
        initial,best=seed_paths(I)
    ub=check(I,best)['z'] if best else INF
    if best:stats['initial_ub']=ub
    serial=count();queue=[(0,next(serial),(),initial)]
    status='OPTIMAL';root=None;last_progress=start
    while queue:
        if queue[0][0]>=ub-EPS:
            queue.clear()
            break
        if clock()>=deadline or (node_limit is not None and stats['nodes']>=node_limit):
            status='TIME_LIMIT' if clock()>=deadline else 'NODE_LIMIT';break
        inherited,num,history,seed=heapq.heappop(queue)
        if inherited>=ub-EPS:continue
        if clock()-last_progress>=60:
            last_progress=clock()
            print('  nodes',stats['nodes'],'LB',round(inherited,4),'UB',ub,'open',len(queue)+1,flush=True)
        stats['nodes']+=1
        if trace is not None:
            trace.append(dict(node=stats['nodes'],time=clock()-start,cg=stats['cg'],
                                lower=inherited,upper=None if ub==INF else ub,depth=len(history),
                                decision=list(history[-1]) if history else None))
        opts,fixes=basic_domains(I,history) if basic else domains(I,history)
        if opts is None or (mode.pruning and conflict(I,opts)):
            stats['invalid_domain' if opts is None else 'pruned']+=1;continue
        try:
            res=master(I,opts,fixes,seed,mode,W,deadline,stats,events=events)
            if res is None:continue
            lower,obj,support,y,cols=res
            if not history:root=obj
            inherited=max(inherited,lower)
            if trace is not None:trace[-1].update(lp=obj,bound=inherited)
            if inherited>=ub-EPS:continue
            rule=branch_rule(I,support,y,mode.branch)
            if rule is None:
                paths=tuple(max((v,p) for h,p,v in support if h==j)[1] for j in range(len(I.jobs)))
                z=check(I,paths)['z']
                if z>obj+1e-5:raise ArithmeticError('integrality recovery')
                if z<ub:ub,best=z,paths
            else:
                stats['branch_'+rule[0]]+=1
                if len(queue)>5000:
                    cols=tuple((j,p) for j,p,_ in support)
                    stats['sparse_seeds']+=1
                for bit in [0,1]:
                    heapq.heappush(queue,(inherited,next(serial),history+(rule+(bit,),),cols))
        except Limit:
            heapq.heappush(queue,(inherited,num,history,seed));status='TIME_LIMIT';break
    if not queue and best is None:status='INFEASIBLE'
    lb=min(ub,queue[0][0]) if queue else ub
    ans=dict(status=status,lb=lb if lb<INF else None,seconds=clock()-start,root=root,
             avg_rmp=stats['sizes']/max(stats['cg'],1),open_nodes=len(queue),**stats)
    if best:ans.update(paths=best,**check(I,best,ub))
    return ans



# Operational reference. Huawei Cloud CCE, "Bin Packing"
# https://support.huaweicloud.com/intl/en-us/usermanual-cce/cce_10_0773.html
# Only the GPU score is taken from CCE. Queue order, multi-period scoring,
# tie breaks and checkpoint accounting are adaptations to the paper's model.
def binpack(I):
    loads=[[0]*(I.T+1) for _ in I.cap]
    plans=[[] for J in I.jobs]
    queue=[(J.tasks[0].r,j,0) for j,J in enumerate(I.jobs)]
    heapq.heapify(queue)
    while queue:
        ready,j,i=heapq.heappop(queue)
        J=I.jobs[j];a=J.tasks[i]
        prev=plans[j][-1][0] if i else -1
        last=I.T+1-sum(b.s for b in J.tasks[i:])
        for s in range(max(a.r,ready),last+1):
            options=[]
            for k in a.K:
                use=loads[k][s:s+a.s]
                if max(use)+a.p<=I.cap[k]:
                    score=(sum(use)+a.p*a.s)/(a.s*I.cap[k])
                    options.append((-score,int(i>0 and k!=prev),k))
            if options:
                k=min(options)[-1]
                for t in range(s,s+a.s):loads[k][t]+=a.p
                plans[j].append((k,s))
                if i+1<len(J.tasks):heapq.heappush(queue,(max(s+a.s,J.tasks[i+1].r),j,i+1))
                break
        else:
            return None  # greedy failure does not prove the model infeasible
    paths=tuple(tuple(g) for g in plans)
    check(I,paths)
    return paths

def policy_result(I,name):
    plan=binpack(I) if name=='BinPack' else first_fit(I)
    if not plan:return dict(status='UNSCHEDULED')
    return dict(status='FEASIBLE',paths=plan,**check(I,plan,nomig=name=='NoMove'))

def initial_primal(I):
    """Two deterministic single-job improvement passes. No other run is read.
    Each trial minimizes the change in active capacity, delay and migration
    conditional on the other schedules. Used identically in all T13R/T18/T24 runs.
    """
    base=binpack(I)
    if not base:return first_fit(I)
    path=list(base)
    load=[[0]*(I.T+1) for k in I.cap]
    def update(j,sign):
        for a,(k,s) in zip(I.jobs[j].tasks,path[j]):
            for t in range(s,s+a.s):load[k][t]+=sign*a.p
    for j in range(len(path)):update(j,1)
    for order in (range(len(path)),reversed(range(len(path)))):
        for j in order:
            J=I.jobs[j];update(j,-1)
            coeff=[]
            for i,(a,(lo,hi)) in enumerate(zip(J.tasks,windows(J,I.T))):
                row={}
                for k in a.K:
                    for s in range(lo,hi+1):
                        used=load[k][s:s+a.s]
                        if max(used)+a.p>I.cap[k]:continue
                        tard=J.delay*max(0,s+a.s-1-J.due) if i==len(J.tasks)-1 else 0
                        row[k,s]=I.idle*I.cap[k]*used.count(0)+tard
                coeff.append(row)
            old=sum(c[x] for c,x in zip(coeff,path[j]))+J.move*sum(a[0]!=b[0] for a,b in zip(path[j],path[j][1:]))
            value,p=min(labels(J,coeff,J.move,0,forward=True))
            if value<old:path[j]=p
            update(j,1)
    ans=tuple(path)
    if check(I,ans)['z']>check(I,base)['z']:raise ArithmeticError('primal heuristic')
    return ans

def inputs():
    raw=zlib.decompress(base64.b64decode(INPUTS))
    if hashlib.sha256(raw).hexdigest()!=DATA_HASH:raise ValueError('Damaged embedded inputs')
    return json.loads(raw)
def make_instance(row):
    kk=tuple(range(len(row['cap'])))
    return Instance(row['name'],row['T'],tuple(row['cap']),row['idle'],
              tuple(Job(tuple(Task(s,p,r,kk)for s,p,r in items),d,late,move)
                    for d,late,move,items in row['jobs']))


def fixed_blocks(I):
    """Time blocks with the same active tasks. None requests the ordinary solver."""
    n=len(I.jobs)
    if any(len(job.tasks)>64 for job in I.jobs):return
    if any(int(v)!=v for v in I.cap) or any(int(a.p)!=a.p for j in I.jobs for a in j.tasks):return
    if n>8 or len(set(I.cap))!=1 or I.idle<=0 or I.T>64:return
    K=set(range(len(I.cap)))
    at=[[-1]*n for t in range(I.T)]
    starts=[];late=0
    for j,J in enumerate(I.jobs):
        seq=[];end=None
        for i,(a,(lo,hi)) in enumerate(zip(J.tasks,windows(J,I.T))):
            if lo!=hi or set(a.K)!=K or (end is not None and end!=lo):return
            seq.append(lo);end=lo+a.s
            for t in range(lo-1,end-1):at[t][j]=i
        late+=J.delay*max(end-1-J.due,0);starts.append(seq)
    blocks=[]
    for t,row in enumerate(at,1):
        if not blocks or blocks[-1][0]!=row:blocks.append((row,[]))
        blocks[-1][1].append(t)
    r=period_min(I)
    q=tuple(r[ts[0]-1] for row,ts in blocks)
    if max(q)>min(3,len(K)):return
    base=late+I.idle*(I.cap[0]*sum(r)-I.work)
    return blocks,starts,q,base

def packings(I,row,q,deadline):
    """One representative of each feasible unlabeled partition."""
    jobs=sorted(((I.jobs[j].tasks[i].p,j) for j,i in enumerate(row) if i>=0),reverse=True)
    assign=[-1]*len(row);room=[I.cap[0]]*q;out=[]
    def extend(d,n):
        if d==len(jobs):
            if n==q:out.append(tuple(assign))
            return
        if d%4==0 and clock()>=deadline:raise Limit
        a,j=jobs[d]
        if n+len(jobs)-d<q:return
        for k in range(min(n+1,q)):
            if room[k]<a:continue
            room[k]-=a;assign[j]=k
            extend(d+1,max(n,k+1))
            room[k]+=a
    extend(0,0)
    return out

def build_profile(I,blocks,q,cache,deadline,stats):
    width=max(q)
    if width>len(I.cap):return
    if width>4:raise ValueError('pattern coding requires at most four labels')
    choices=[]
    for h,((row,_),r) in enumerate(zip(blocks,q)):
        if (h,r) not in cache:cache[h,r]=packings(I,row,r,deadline)
        if not cache[h,r]:return
        choices.append(cache[h,r])
    # Relabel the bins of one anchor block by first use. Across each
    # boundary, preserve the IDs common to both periods and reuse any free
    # IDs. This cannot increase migration for gapless chains.
    pivot=min((len(p),h) for h,p in enumerate(choices) if q[h]>=max(1,width-1))[1]
    pats=[]
    for h,(r,p) in enumerate(zip(q,choices)):
        if r==0 or h==pivot:arr=np.array(p,dtype=np.int16)
        else:
            relabel=np.array([perm+(-1,) for perm in permutations(range(width),r)],dtype=np.int16)
            arr=relabel[:,np.array(p)].reshape(-1,len(I.jobs))
        pats.append(arr)
    stats['patterns']+=sum(map(len,pats))
    edges=[]
    for (a,_),(b,_) in zip(blocks,blocks[1:]):
        keep=[j for j,(u,v) in enumerate(zip(a,b)) if u==v and u>=0]
        move=[j for j,(u,v) in enumerate(zip(a,b)) if u>=0 and v>=0 and u!=v]
        edges.append((keep,move))
    return pats,pivot,edges,width

def filter_profile(pats,edges):
    # Shared tasks have to keep their node across a block boundary.
    # On a chain, forward and backward support suffice for feasibility.
    p=list(pats)
    for order,delta in ((range(1,len(p)),-1),(range(len(p)-2,-1,-1),1)):
        for h in order:
            shared=edges[min(h,h+delta)][0]
            if not shared:continue
            weights=4**np.arange(len(shared))
            allow=set((p[h+delta][:,shared]@weights).tolist())
            ok=[x in allow for x in (p[h][:,shared]@weights).tolist()]
            if not all(ok):
                if not any(ok):return
                p[h]=p[h][ok]
    return p

def greedy_profile(I,p,edges,pivot,blocks,starts):
    # Feasible initial columns, with no solver or reference schedule.
    pick=[None]*len(p);pick[pivot]=p[pivot][0]
    for order,d in ((range(pivot-1,-1,-1),1),(range(pivot+1,len(p)),-1)):
        for h in order:
            keep,moving=edges[min(h,h+d)]
            prev=pick[h+d];c=p[h]
            if keep:c=c[(c[:,keep]==prev[keep]).all(axis=1)]
            if moving and len(c)>1:
                cost=(c[:,moving]!=prev[moving])@np.array([I.jobs[j].move for j in moving])
                pick[h]=c[cost.argmin()]
            else:pick[h]=c[0]
    plan=[[None]*len(s) for s in starts]
    for (row,_),a in zip(blocks,pick):
        for j,i in enumerate(row):
            if i>=0:plan[j][i]=(int(a[j]),starts[j][i])
    return tuple(map(tuple,plan))

def projected_domains(I,blocks,starts,p,width):
    opts=[[None]*len(s) for s in starts];fixes={}
    for (row,ts),a in zip(blocks,p):
        for j,i in enumerate(row):
            if i>=0 and opts[j][i] is None:
                opts[j][i]=[(k,starts[j][i]) for k in sorted(set(a[:,j].tolist()))]
        for k in range(width):
            u=(a==k).any(axis=1)
            if u.all() or not u.any():
                for t in ts:fixes[k,t]=int(u[0])
    return opts,fixes

def restrict_profile(blocks,p,rule,bit):
    kind,j,i,k,t=rule
    child=list(p)
    split=False
    for h,(row,ts) in enumerate(blocks):
        if kind=='active':
            if t not in ts:continue
            test=(p[h]==k).any(axis=1)
        else:
            # Fixed start makes each fractional interval/period rule an
            # assignment split. No other kind may enter this routine.
            if kind not in ('interval','period','assign'):raise ValueError(rule)
            if row[j]!=i:continue
            test=p[h][:,j]==k
        if not (test==bit).any():return
        child[h]=p[h][test==bit]
        split |= len(child[h])<len(p[h])
    if not split:raise ArithmeticError('nonseparating branch')
    return child

def profile_bpc(I,mode,W=None,seconds=3600,events=None):
    """Exhaust constant-activation profiles in lower-bound order. For
    unsupported data or an unresolved tail, restart general exact BPC."""
    if mode==CONTROL:raise ValueError('Control never uses fixed-start profiles')
    start=clock();deadline=start+seconds
    data=fixed_blocks(I);ub=INF;best=None;bound=0
    stats=Counter(nodes=0,cg=0,profiles=0,certificates=0,iql_calls=0,pruned=0,early=0)
    log=[]
    def result(status):
        if status=='TIME_LIMIT' and log:log[-1]['status']='interrupted'
        r=dict(status=status,lb=ub if status=='OPTIMAL' else min(bound,ub),
               profiles_log=log,**stats)
        if best is not None:r.update(paths=best,**check(I,best,ub))
        r['seconds']=clock()-start
        return r
    def fallback(reason):
        if clock()>=deadline:return result('TIME_LIMIT')
        out=bpc(I,mode,W,deadline-clock(),events=events)
        out.update(fallback=reason,profiles_log=log,seconds=clock()-start)
        if best is not None and out['status']=='TIME_LIMIT' and out.get('z',INF)>ub:
            out.update(paths=best,**check(I,best))
        if out['lb'] is not None:out['lb']=max(bound,out['lb'])
        return out
    if mode.branch not in ('step','interval'):raise ValueError('unsupported split')
    if not math.isfinite(seconds) or seconds<0:raise ValueError('expected finite nonnegative seconds')
    if data is None:return fallback('outside fixed-start domain')
    blocks,starts,q0,base=data;unit=I.cap[0]*I.idle
    cache={};stats['period_lb']=base
    try:
        for surplus in (0,1):
            bound=base+unit*surplus
            if ub<=bound+EPS:return result('OPTIMAL')
            for extra in ([-1] if not surplus else range(len(q0))):
                if clock()>=deadline:raise Limit
                if extra>=0 and len(blocks[extra][1])!=1:continue
                q=tuple(r+(h==extra) for h,r in enumerate(q0))
                if any(r>sum(i>=0 for i in row) for r,(row,_) in zip(q,blocks)):continue
                stats['profiles']+=1
                entry=dict(counts=q,floor=bound,status='infeasible');log.append(entry)
                setup=build_profile(I,blocks,q,cache,deadline,stats)
                if setup is None:continue
                raw,pivot,edges,width=setup
                J=replace(I,cap=I.cap[:width],jobs=tuple(
                    replace(job,tasks=tuple(replace(a,K=tuple(range(width))) for a in job.tasks))
                    for job in I.jobs))
                profile=tuple(r for r,(_,ts) in zip(q,blocks) for _ in ts)
                stack=[(bound,raw,())]
                while stack:
                    if clock()>=deadline:raise Limit
                    inherited,raw,old=stack.pop()
                    if inherited>=ub-EPS:continue
                    stats['nodes']+=1
                    p=filter_profile(raw,edges)
                    if p is None:stats['incompatible']+=1;continue
                    seed=greedy_profile(J,p,edges,pivot,blocks,starts)
                    val=check(I,seed)['z']
                    if 'initial_ub' not in stats:stats['initial_ub']=val
                    if val<ub:ub,best=val,seed
                    entry['status']='closed'
                    if inherited>=ub-EPS:stats['by_floor']+=1;continue
                    opts,fixes=projected_domains(J,blocks,starts,p,width)
                    if mode.pruning and conflict(J,opts):stats['pruned']+=1;continue
                    t0=clock()
                    res=master(J,opts,fixes,tuple(enumerate(seed))+old,mode,W,deadline,
                               stats,events=events,profile=profile)
                    stats['cg_wall']+=clock()-t0
                    if res is None:raise ArithmeticError('feasible seed rejected')
                    lower,obj,support,y,cols=res
                    if not old:entry.update(lp=obj,seed=val)
                    inherited=max(inherited,lower)
                    if inherited>=ub-EPS:continue
                    rule=branch_rule(J,support,y,mode.branch)
                    if rule is None:
                        paths=tuple(max((w,v) for h,v,w in support if h==j)[1] for j in range(len(I.jobs)))
                        z=check(I,paths)['z']
                        if z>obj+1e-5:raise ArithmeticError('integrality recovery')
                        if z<ub:ub,best=z,paths
                        continue
                    stats['branch_'+rule[0]]+=1
                    for bit in (0,1):
                        child=restrict_profile(blocks,p,rule,bit)
                        if child is not None:stack.append((inherited,child,cols))
            bound=base+unit*(surplus+1)
            if ub<=bound+EPS:return result('OPTIMAL')
    except Limit:return result('TIME_LIMIT')
    return fallback('remaining activation profiles')




# Equal limits per exact method. Each method reconstructs its own starting
# solution and never sees a previous run's bound, time, trajectory or solution.
METHODS=('BinPack','NoMove','Gurobi','Control','Enhanced')
EXACT=METHODS[2:]
HW='https://support.huaweicloud.com/intl/en-us/usermanual-cce/cce_10_0773.html'
GR='https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/model.html#attrmipgap'

def normal_gap(ub,lb):
    if ub is None or lb is None or ub==0:return None
    return abs(ub-lb)/abs(ub)

def run_one(I,method,limit,folder,tag,plain):
    start=clock()
    if method in METHODS[:2]:
        r=policy_result(I,method)
        engine='Ready-time GPU BinPack' if method=='BinPack' else 'Job FCFS best fit, no migration'
    elif method=='Gurobi':
        logfile=folder/(tag+'.log')
        if logfile.exists():
            logfile.rename(folder/(tag+'.previous-'+str(time.time_ns())+'.log'))
        # Gurobi file names are relative to the run folder for non-ASCII Windows user paths.
        old=os.getcwd()
        try:
            os.chdir(folder)
            r=compact(I,limit,logfile.name)
        finally:os.chdir(old)
        engine='Strengthened M1'
    elif method=='Control':
        r=bpc(I,CONTROL,seconds=limit)
        engine='Control / period bounds and identical nodes, forward DP'
        r['gap']=normal_gap(r.get('z'),r.get('lb'))
        r['configuration']=dict(asdict(CONTROL),profiles=False,initialization='min(FCFS,BinPack)',symmetry='active runs and first-use rank',forced_activation=True)
    elif method=='Enhanced':
        W=np.array(MODEL,dtype=np.float64)
        if W.shape!=(15,10) or not np.isfinite(W).all():raise ValueError('IQL weights')
        if not plain:
            r=profile_bpc(I,ENHANCED,W,seconds=limit)
            engine='Fixed-start profile BPC' if not r.get('fallback') else 'Profiles + BPC fallback'
        else:
            r=bpc(I,ENHANCED,W,seconds=limit)
            engine='Enhanced BPC / general tree'
        r['gap']=normal_gap(r.get('z'),r.get('lb'))
        r['configuration']=dict(asdict(ENHANCED),profiles=not plain)
    else:
        raise ValueError(method)
    r['wall']=clock()-start
    r.update(engine=engine,method=method)
    audit_one(I,r)
    return r

def audit_one(I,r):
    z=r.get('z');lb=r.get('lb')
    if r['method']=='Control':
        if r.get('configuration')!=dict(asdict(CONTROL),profiles=False,initialization='min(FCFS,BinPack)',symmetry='active runs and first-use rank',forced_activation=True):
            raise ArithmeticError('Incorrect Control BPC configuration')
        seeds=[r[k] for k in ('seed_FCFS','seed_BinPack') if k in r]
        if seeds and (r['initial_ub']!=min(seeds) or r['z']>min(seeds)):
            raise ArithmeticError('Invalid Control warm start')
        for key in ('profiles','patterns','branch_interval','iql_calls','early','pruned','invalid_domain'):
            if r.get(key,0):raise ArithmeticError('Unexpected Control BPC acceleration: '+key)
    if r['method']=='Enhanced' and r.get('iql_calls',0)!=r.get('cg',0):
        raise ArithmeticError('Missing IQL action in ordinary column generation')
    for k in ('z','lb','wall','gap'):
        if r.get(k) is not None and not math.isfinite(r[k]):
            raise ArithmeticError('Nonfinite '+k)
    if z is not None:
        c=check(I,r['paths'],nomig=r['method']=='NoMove')
        for k in ('idle','delay','migration','moves','active_slots','moved_jobs'):
            if c[k]!=r.get(k):raise ArithmeticError('Audit mismatch '+k)
        r['schedule_cost']=c['z']
        if c['z']>z+1e-4 or (r['method']!='Gurobi' and abs(c['z']-z)>1e-4):
            raise ArithmeticError('Incumbent cost inconsistent with schedule')
        if lb is not None and lb>c['z']+1e-4:raise ArithmeticError('Bound above feasible cost')
        r['tardy_hours']=sum(max(0,path[-1][1]+J.tasks[-1].s-1-J.due) for path,J in zip(r['paths'],I.jobs))
        r['late_jobs']=sum(path[-1][1]+J.tasks[-1].s-1>J.due for path,J in zip(r['paths'],I.jobs))
        r['waste_hours']=int(round(c['idle']/I.idle))
    if r.get('status')=='OPTIMAL' and r['method']=='Gurobi' and r.get('gap') is not None and r['gap']>1e-6:
        raise ArithmeticError('Unclosed native gap')
    if r.get('status')=='OPTIMAL':
        if z is None or lb is None or abs(z-lb)>1e-4:raise ArithmeticError('Invalid optimality flag')
    if r['method']=='Gurobi' and r.get('gap') is not None:
        calc=normal_gap(z,lb)
        if calc is not None and abs(calc-r['gap'])>1e-6:
            raise ArithmeticError('Check native MIPGap vs ObjBound and ObjVal')
    return True

def issue(results):
    if any(r.get('status')=='ERROR' for r in results.values()):return 'ERROR'
    ub=[r['schedule_cost'] for r in results.values() if r.get('schedule_cost') is not None]
    lb=[r['lb'] for r in results.values() if r.get('lb') is not None]
    if ub and ((lb and max(lb)>min(ub)+1e-4) or any(r.get('status')=='INFEASIBLE' for r in results.values())):
        return 'CONFLICT'
    if any(r.get('status') in ('NUMERIC','SUBOPTIMAL','INF_OR_UNBD','UNBOUNDED') for r in results.values()):return 'REVIEW'
    if len(results)<5:return 'PARTIAL'
    return 'OK'

def shaobj(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def read_json(f):
    return json.loads(f.read_text(encoding='utf-8'))

def manifest(args,ds):
    versions=dict(python=platform.python_version(),os=platform.platform(),cpu=platform.processor(),
                  numpy=np.__version__,gurobi=list(gp.gurobi.version()) if gp else None,
                  host_hash=hashlib.sha256(socket.gethostname().encode()).hexdigest()[:12])
    shared=dict(revision='62v5-control-ISG1',run=args.run,seconds=args.seconds,threads=1,seed=0,
                cuts='automatic',tolerances='MIPGap=0, MIPGapAbs=0, Feas/IntFeas/Opt=1e-9',
                version=versions,base_code_sha256=ENGINE_SHA,policy_sha256=WEIGHTS_SHA,
                config=15,epsilon=0.005,tau=1000,discount=0.8)
    return dict(common=shared,group=GROUP,dataset=ds,script=sha(__file__),data=DATA_HASH,
                preset='plain' if args.plain else 'standard',
                Control=dict(asdict(CONTROL),profiles=False,initialization='min(FCFS,BinPack)',symmetry='active runs and first-use rank',forced_activation=True),
                Enhanced=dict(asdict(ENHANCED),profiles=not args.plain))

def record(path,r,signature):
    dump(path,dict(signature=signature,checksum=shaobj(r),result=r))

def collect(rows,folder,proto):
    group=proto['group'];ds=proto['dataset']
    items=[]
    for row in rows:
        n=row['index']
        label=str(n)+('R' if ds=='T13R' and n in (3,10) else '')
        item=dict(group='ISG'+str(group),ID=label,horizon=row['T'],dataset=ds,
                  seed=row['seed'],source=row['source'],digest=row['digest'],results={})
        I=make_instance(row)
        for meth in METHODS:
            path=folder/f'{n:02d}_{meth}.json'
            if not path.is_file():continue
            data=read_json(path)
            r=data['result']
            if data['signature']!=shaobj([proto,row['digest'],meth]) or data['checksum']!=shaobj(r):
                raise ValueError(f'Damaged or incompatible record {path}')
            if r['method']!=meth:raise ValueError(path)
            if r['status']!='ERROR':audit_one(I,r)
            item['results'][meth]=r
        item['check']=issue(item['results'])
        items.append(item)
    return items

def plan_rows(rows,items):
    data=[]
    for row,item in zip(rows,items):
        for name,r in item['results'].items():
            if not r.get('paths'):continue
            pos=0
            for j,path in enumerate(r['paths']):
                previous=None
                for i,(k,t) in enumerate(path):
                    dur,p,release=row['jobs'][j][3][i]
                    data.append([item['group'],item['ID'],name,row['jobids'][j],row['taskids'][pos],i+1,
                                 row['nodeids'][k],t,t+dur-1,p,int(i>0 and previous!=k)])
                    previous=k;pos+=1
    return data


# Minimal native OOXML writer. No Office, macros, JavaScript or network
# connection required on the laboratory computer. Formula caches contain
# numbers computed from the unrounded records, including negative savings.
SS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG='http://schemas.openxmlformats.org/package/2006/relationships'
XML='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
def colname(i):
    s=''
    while i:
        i,a=divmod(i-1,26);s=chr(65+a)+s
    return s
def safe(x):
    return escape(re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',str(x)))
def css():
    fmts=['#,##0.00','0.0000','0.00%;[Red](0.00%);0.00%','0.00"x"','#,##0','#,##0.0000']
    codes=''.join(f'<numFmt numFmtId="{164+i}" formatCode="{v.replace(chr(34),"&quot;")}"/>' for i,v in enumerate(fmts))
    fonts=''
    for size,color,bold in [(10,'20364B',0),(14,'FFFFFF',1),(10,'FFFFFF',1),(10,'304E61',0),(10,'123A52',1),(10,'08604B',1),(10,'913C17',1)]:
        fonts+=f'<font>{"<b/>" if bold else ""}<sz val="{size}"/><color rgb="FF{color}"/><name val="Calibri"/></font>'
    fills='<fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
    for color in ['17344C','246477','EAF3F7','F2F7FA','FFFFFF','DCE9EE','DCF1E8','FFF0D9','435771']:
        fills+=f'<fill><patternFill patternType="solid"><fgColor rgb="FF{color}"/><bgColor indexed="64"/></patternFill></fill>'
    xf=[]
    def style(font,fill,num=0,align='center',wrap=0):
        xf.append(f'<xf numFmtId="{num}" fontId="{font}" fillId="{fill}" borderId="0" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyAlignment="1"><alignment horizontal="{align}" vertical="center" wrapText="{wrap}"/></xf>')
    style(0,0,0,'general')
    style(1,2,0,'left');style(3,4,0,'left',1)
    style(2,3,0,'center',1);style(2,10,0,'center',1)
    style(5,8);style(6,9)
    for level,fill in enumerate([6,5,7]):
        for k in range(8):
            style(4 if level==2 else 0,fill,0 if k<2 else 162+k,
                  'center' if k==0 else 'left' if k==1 else 'right',int(k==1))
    return XML+f'<styleSheet xmlns="{SS}"><numFmts count="{len(fmts)}">{codes}</numFmts><fonts count="7">{fonts}</fonts><fills count="11">{fills}</fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="{len(xf)}">{"".join(xf)}</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>'

@dataclass
class Calc:
    formula:str
    cached:object

def cell(addr,value,style):
    prefix=f'<c r="{addr}" s="{style}"'
    if isinstance(value,Calc):
        v=value.cached
        kind=' t="str"' if v is None else ''
        return prefix+kind+f'><f>{safe(value.formula)}</f><v>{"" if v is None else v}</v></c>'
    if value is None:return prefix+'/>'
    if isinstance(value,(int,float,np.integer,np.floating)):
        if not math.isfinite(value):raise ArithmeticError(addr)
        return prefix+f'><v>{value}</v></c>'
    return prefix+f' t="inlineStr"><is><t xml:space="preserve">{safe(value)}</t></is></c>'

def page(title,note,columns,rows,*,means=(),heads=(),freeze=2,height=19,filter_on=True):
    # column spec = (heading, width, format). Center, text, cost, seconds,
    # percentage, speed ratio, integer, bound.
    w=len(columns);last=colname(w)
    if not rows:rows=[[None]*w]
    widths=''.join(f'<col min="{i}" max="{i}" width="{c[1]}" customWidth="1"/>' for i,c in enumerate(columns,1))
    band=[]
    def add(i,text,h):
        band.append(f'<row r="{i}" ht="{h}" customHeight="1">{text}</row>')
    add(2,cell('A2','  '+title,1),30)
    add(3,cell('A3','  '+note,2),35)
    add(4,''.join(cell(colname(i)+'4',c[0],3 if i not in heads else 4)for i,c in enumerate(columns,1)),37)
    for index,row in enumerate(rows,5):
        if len(row)!=w:raise ValueError((title,len(row),w))
        cells=[]
        for i,(value,(_,_,kind)) in enumerate(zip(row,columns),1):
            sty=7+8*((index-5)%2)+kind
            if isinstance(value,str):
                if value in ('OPTIMAL','OK','FEASIBLE'):sty=5
                if value in ('UNSCHEDULED','TIME_LIMIT','INFEASIBLE','PARTIAL','REVIEW','CONFLICT','ERROR','NUMERIC','UNBOUNDED','NO_INCUMBENT'):sty=6
            cells.append(cell(colname(i)+str(index),value,sty))
        add(index,''.join(cells),height)
    stop=len(rows)+4
    if means:
        for r,label in [(stop+1,'Mean'),(stop+2,'Valid n')]:
            cells=cell('A'+str(r),label,23)
            for i in range(2,w+1):
                val=None
                if i in means:
                    ran=colname(i)+'5:'+colname(i)+str(stop)
                    ns=[q[i-1].cached if isinstance(q[i-1],Calc) else q[i-1] for q in rows]
                    ns=[v for v in ns if isinstance(v,(float,int))]
                    if r==stop+1:val=Calc(f'IF(COUNT({ran})>0,AVERAGE({ran}),"")',mean(ns) if ns else None)
                    else:val=Calc(f'COUNT({ran})',len(ns))
                cells+=cell(colname(i)+str(r),val,23+(columns[i-1][2] if r==stop+1 else 6))
            add(r,cells,23)
    fixed='bottomRight' if freeze else 'bottomLeft'
    extra=f'xSplit="{freeze}"' if freeze else ''
    start=colname(freeze+1)+'5'
    grid=f'<sheetViews><sheetView workbookViewId="0" showGridLines="0" zoomScale="85"><pane {extra} ySplit="4" topLeftCell="{start}" activePane="{fixed}" state="frozen"/><selection pane="{fixed}" activeCell="{start}" sqref="{start}"/></sheetView></sheetViews>'
    filters=f'<autoFilter ref="A4:{last}{stop}"/>' if filter_on else ''
    # Limit the title span so that long technical sheets are readable on opening.
    v=0;span=w
    for i,c in enumerate(columns,1):
        v+=c[1]
        if v>138:span=i;break
    merges=''.join(f'<mergeCell ref="A{x}:{colname(span)}{x}"/>'for x in (2,3))
    return (XML+f'<worksheet xmlns="{SS}"><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>'
            +f'<dimension ref="A1:{last}{stop+2*bool(means)}"/>'+grid
            +f'<sheetFormatPr defaultRowHeight="16"/><cols>{widths}</cols><sheetData>{"".join(band)}</sheetData>'
            +filters+f'<mergeCells count="2">{merges}</mergeCells><printOptions horizontalCentered="1"/>'
            +'<pageMargins left="0.3" right="0.3" top="0.5" bottom="0.5" header="0.2" footer="0.2"/><pageSetup orientation="landscape" paperSize="9" fitToWidth="1" fitToHeight="0"/></worksheet>')

def save_xlsx(path,tabs):
    tmp=path.with_name(path.stem+'.'+str(os.getpid())+'.tmp')
    def rels(l):
        return XML+f'<Relationships xmlns="{PKG}">'+''.join(f'<Relationship Id="rId{i}" Type="{REL}/{typ}" Target="{target}"/>' for i,(typ,target) in enumerate(l,1))+'</Relationships>'
    links=[];sheets='';ct='application/vnd.openxmlformats-officedocument.spreadsheetml.'
    types=XML+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
    with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        z.writestr('_rels/.rels',rels([('officeDocument','xl/workbook.xml')]))
        for i,(name,xml) in enumerate(tabs.items(),1):
            f=f'worksheets/sheet{i}.xml'
            links.append(('worksheet',f))
            types+=f'<Override PartName="/xl/{f}" ContentType="{ct}worksheet+xml"/>'
            sheets+=f'<sheet name="{name}" sheetId="{i}" r:id="rId{i}"/>'
            z.writestr('xl/'+f,xml)
        links.append(('styles','styles.xml'))
        types+=f'<Override PartName="/xl/styles.xml" ContentType="{ct}styles+xml"/><Override PartName="/xl/workbook.xml" ContentType="{ct}sheet.main+xml"/></Types>'
        z.writestr('xl/styles.xml',css())
        z.writestr('xl/_rels/workbook.xml.rels',rels(links))
        z.writestr('xl/workbook.xml',XML+f'<workbook xmlns="{SS}" xmlns:r="{REL}"><bookViews><workbookView activeTab="0"/></bookViews><sheets>{sheets}</sheets><calcPr calcId="191029" fullCalcOnLoad="1" calcMode="auto"/></workbook>')
        z.writestr('[Content_Types].xml',types)
    try:os.replace(tmp,path)
    except PermissionError:
        path=path.with_name(path.stem+'_latest.xlsx')
        try:os.replace(tmp,path)
        except PermissionError:
            path=path.with_name(path.stem+'_'+str(time.time_ns())+'.xlsx')
            os.replace(tmp,path)
        print('Excel file open. Saved to',path,flush=True)
    return path

def difference(a,b,aa,bb):
    # Signed cost reduction. A timeout incumbent is eligible. Undefined when no pair exists.
    val=(a-b)/a if a not in (0,None) and b is not None else None
    return Calc(f'IF(AND(ISNUMBER({aa}),ISNUMBER({bb}),{aa}<>0),({aa}-{bb})/{aa},"")',val)
def ratio(a,b,aa,bb,sa,sb):
    v=a['wall']/b['wall'] if a.get('status')==b.get('status')=='OPTIMAL' and b['wall']>0 else None
    return Calc(f'IF(AND({sa}="OPTIMAL",{sb}="OPTIMAL",ISNUMBER({aa}),ISNUMBER({bb}),{bb}>0),{aa}/{bb},"")',v)
def cols(labels,widths,kinds):
    z=labels.split('|')
    if len(z)!=len(widths) or len(z)!=len(kinds):raise ValueError((z,widths,kinds))
    return list(zip(z,widths,map(int,kinds)))

def comparative(items,heading,ds):
    t4=heading=='Table 4'
    if t4:
        spec=cols('Group|ID|Gurobi UB|Gurobi LB|Gurobi MIP gap|TG (s)|ZB|TB (s)|ZE|TE (s)|Relative diff. (G − E) / G|TB / TE|Gurobi status|Control status|Enhanced status|Check',
               [12,9,15,16,15,14,14,14,14,14,19,14,19,19,19,14],'0027432323450000')
    else:
        spec=cols('Group|ID|ZG (UB)|TG (s)|ZB|TB (s)|ZE|TE (s)|Relative diff. (G − E) / G|TG / TE|TB / TE|Gurobi LB|Gurobi MIP gap|Gurobi status|Control status|Enhanced status|Check',
             [12,9,15,14,14,14,14,14,19,14,14,16,15,19,19,19,14],'00232323455740000')
    body=[]
    for j,item in enumerate(items,5):
        m=item['results']
        g,b,e=[m.get(x,{}) for x in EXACT]
        bad=item['check'] in ('ERROR','CONFLICT','REVIEW')
        z,zb,ze=[v.get('z')for v in [g,b,e]]
        tg,tb,te=[v.get('wall') for v in (g,b,e)]
        tail=[v.get('status','Pending')for v in (g,b,e)]+[item['check']]
        refs=lambda letters:[c+str(j) for c in letters]
        if t4:
            line=[z,g.get('lb'),g.get('gap'),tg,zb,tb,ze,te]
            line+=[difference(z,ze,*refs('CI')),ratio(b,e,*refs('HJNO'))] if not bad else [None]*2
        else:
            line=[z,tg,zb,tb,ze,te]
            line+=[difference(z,ze,*refs('CG')),ratio(g,e,*refs('DHNP')),ratio(b,e,*refs('FHOP'))] if not bad else [None]*3
            line+=[g.get('lb'),g.get('gap')]
        body.append([item['group'],item['ID']]+line+tail)
    note='Z is the best feasible cost found by each method. Gurobi reports its own MIP gap. Relative differences use paired costs. Speed ratios require two proven optima. Blank cells indicate unavailable values.'
    return page(heading+'   |   '+ds,note,spec,body,means=(5,11,12) if t4 else (9,10,11,13),
                heads=(7,8,11,12) if t4 else (5,6,9,10,11))


def tables(items,proto,plans=(),combined=False):
    heading='Table 4' if GROUP==3 else 'Table 3'
    shared=proto['common']
    label=('ISG1 + ISG2' if combined else 'ISG'+str(proto['group']))+'   /   '+(' + '.join(dict.fromkeys(q['dataset']for q in items)))
    completed=sum(len(q['results']) for q in items)
    label+=f"   /   {shared['run']}   /   {completed} of {len(items)*5} records   /   {shared['seconds']:g} s per solver"
    out={heading:comparative(items,heading,label)}
    compare=[];long=[];audit=[];sources=[]
    for j,q in enumerate(items,5):
        m=q['results'];bad=q['check'] in ('ERROR','CONFLICT','REVIEW')
        p,n,g,b,e=[m.get(k,{}) for k in METHODS]
        vals=[v.get('z')for v in (p,n,g,b,e)]
        pair=lambda a,k:None if bad else difference(vals[a],vals[k],colname(3+a)+str(j),colname(3+k)+str(j))
        e0=e.get('initial_ub')
        compare.append([q['group'],q['ID']]+vals+[pair(0,4),pair(1,4),pair(0,2),pair(0,3),e0,
                None if bad else difference(e0,vals[4],f'L{j}',f'G{j}'),e.get('status','Pending'),q['check']])
        for name in METHODS:
            if name not in m:continue
            r=m[name]
            get=r.get
            long.append([q['group'],q['ID'],name,get('status'),get('z'),get('lb'),get('gap'),get('wall'),
                  get('schedule_cost'),get('idle'),get('delay'),get('migration'),get('waste_hours'),
                  get('tardy_hours'),get('moves'),get('moved_jobs'),get('late_jobs'),get('active_slots'),
                  get('migration_rate'),get('idle_rate'),get('solver_slack')])
            if name in EXACT:
                audit.append([q['group'],q['ID'],name,get('status'),get('engine'),get('nodes'),
                    get('cg'),get('pp'),get('iql_calls'),get('certificates'),get('open_nodes'),get('root'),
                    get('initial_ub'),get('build'),get('solve'),get('solcount'),get('raw_bound'),get('solver_status'),
                    get('work'),get('max_violation'),get('error','')])
        sources.append([q['group'],q['ID'],q['dataset'],q['seed'],q['horizon'],q['source'],q['digest']])
    out['Policies']=page('Policy comparisons   |   '+label,
        'B = Control, E = Enhanced, G = Gurobi. Positive values favor the second method. Means use valid pairs, including feasible incumbents at the time limit.',
        cols('Group|ID|BinPack|NoMove|Gurobi|Control|Enhanced|BinPack vs E|NoMove vs E|BinPack vs G|BinPack vs B|Initial UB (E)|Initial vs E|E status|Check',
             [12,9,14,14,14,14,14,16,16,16,16,15,15,20,14],'002222244442400'),
        compare,means=(8,9,10,11,13),heads=(8,9,10,11,13))
    out['Results']=page('Cost components and bounds   |   '+label,
        'UB is the method’s reported incumbent. Components reprice its schedule. M1 slack is the solver objective less this repriced cost. Gap is native for Gurobi and computed from the BPC frontier for BPC.',
        cols('Group|ID|Method|Status|UB / cost|LB|Gap|Wall (s)|Schedule cost|Idle cost|Tardy cost|Move cost|Idle GPU-h|Tardy hours|Moves|Jobs moved|Late jobs|Active node-h|Moved jobs (%)|Idle (%)|M1 slack',
        [12,9,15,20,15,17,14,15,16,14,14,14,14,14,12,14,12,15,15,13,14],'000027432222666666442'),
        long,freeze=3,heads=(9,10,11,12,13,14,15,16,17,18))
    out['Audit']=page('Search diagnostics   |   '+label,
        'BPC counts refer to its own tree. M1 time is split into construction and optimization. All elapsed times are in seconds. Missing quantities do not represent zeros.',
        cols('Group|ID|Method|Status|Engine|Nodes|CG iterations|Pricing calls|IQL calls|LP certificates|Open nodes|Root LP|Initial UB|Build (s)|Optimize (s)|SolCount|ObjBoundC|Status code|Work units|Max violation|Error',
        [12,9,15,20,32,13,14,15,14,16,14,15,14,14,15,13,17,14,14,16,65],'000016666667233676701'),audit,freeze=3,heads=(7,8,9,10,11,12,13),height=25)
    out['Inputs']=page('Input identifiers   |   '+label,
        'File hashes refer to the original Excel inputs. R marks the two replacements in the 13-period ISG2 set. The 18-period set uses different data.',
        cols('Group|ID|Dataset|Seed|Periods|Workbook|SHA-256',[12,10,14,13,13,43,82],'0000011'),sources)
    if plans:
        out['Schedules']=page('Independently checked schedules   |   '+label,
              'Task, job and node IDs refer to the instance workbook. Start and end periods are inclusive. Move is 1 if the node changed since the preceding task.',
              cols('Group|ID|Method|Job|Task|Order|Node|Start|End|GPUs|Move',[12,10,16,14,14,12,14,12,12,12,12],'00000000000'),
              plans,freeze=3)
    info=[
        ['Coverage','A method is pending until its record is saved. A timeout may have a feasible incumbent, a bound, both, or neither. Missing values remain blank.'],
        ['Comparison','For positive Gurobi incumbent G and Enhanced incumbent E, the signed relative difference is (G − E) / G. This is not an optimality certificate.'],
        ['Certified gap','Native Gurobi MIPGap uses the absolute difference between ObjVal and ObjBound divided by the absolute incumbent. Infinite or unavailable values are blank.'],
        ['BPC gap','BPC reports its incumbent and the least valid lower bound on the open frontier. At a proven optimum its two bounds agree.'],
        ['Time ratios','TG / TE and TB / TE use full wall times only when both corresponding methods prove optimality. Ratios and means use unrounded observations.'],
        ['BinPack','Order ready tasks by availability and job ID. Reserve the earliest feasible start. Maximize mean GPU allocation over its duration, then prefer the current node and the lowest node ID.'],
        ['NoMove','In release order with job ID ties, reserve the entire job on one eligible node. Prefer earlier completion, lower cumulative residual capacity, then lower node ID.'],
        ['Interpretation','Policy differences use (policy cost − method cost) / policy cost on feasible pairs. These are offline model costs. Time-limited solutions need not be optimal.'],
        ['Initial UB','Control constructs FCFS and BinPack internally and takes the cheaper feasible start, or uses Phase I if both fail. Enhanced uses a profile seed in standard mode. Initial vs E measures improvement after initialization.'],
        ['Control BPC','Forward DP on exact states, full pricing, up to 20 negative columns per iteration, period and activation branching. Includes (2-1), (B2-3), period bounds, forced activation and identical-node symmetry. No IQL, time tightening, dominance, profiles or pre-CG pruning.'],
        ['Enhanced BPC','Inequalities (2-1) and (B2-3), tightened windows, bidirectional dominance and binary search, frozen IQL, interval branching with fallback, and branch-history pruning.'],
        ['ISG1','Only Enhanced uses fixed-start profiles in standard mode. Plain mode disables these profiles. A zero IQL count is possible when a bound closes a profile before ordinary CG.'],
        ['Memory','When more than 5,000 BPC nodes are open, child nodes inherit the positive LP columns. Exact pricing remains active at every node.'],
        ['Checks','OK indicates no detected inconsistency, not optimality. ERROR, REVIEW or CONFLICT suppress comparisons for that row. PARTIAL denotes missing methods.'],
        ['Run',str(shared['run'])+' | '+str(shared['seconds'])+' s per exact method | '+proto['preset']+' | single thread | seed 0 | automatic Gurobi cuts.'],
        ['Software',str(shared['version'])],
        ['Frozen IQL','Config 15, learning rate 0.005, reward weight 1000, discount 0.8. Weight archive SHA-256 '+WEIGHTS_SHA],
        ['CCE bin packing',HW],['Gurobi attributes',GR]]
    out['Notes']=page('Reporting definitions and configuration',
        'Use the original method statuses with all manuscript values. Detailed JSON files and Gurobi logs are retained beside this workbook.',
        [('Item',28,1),('Definition',119,1)],info,freeze=0,height=39,filter_on=False)
    return out

def publish(base,folder,rows,proto,final=False):
    items=collect(rows,folder,proto)
    plans=plan_rows(rows,items) if final else []
    label=folder.name
    path=save_xlsx(base/(label+'.xlsx'),tables(items,proto,plans))
    if final:
        slim=[]
        for x in items:
            slim.append(dict(x,results={k:{a:b for a,b in y.items() if a not in ('paths','profiles_log')}for k,y in x['results'].items()}))
        part=dict(items=slim,proto=proto)
        dump(folder/'summary.json',dict(content=part,checksum=shaobj(part)))
        print('Saved:',path,flush=True)
        if GROUP in (1,2):
            others=['ISG2_T13R','ISG2_T18'] if GROUP==1 else ['ISG1_T12']
            for other in others:
                f=base/other/'summary.json'
                if not f.is_file():continue
                data=read_json(f)
                if shaobj(data['content'])!=data['checksum']:raise ArithmeticError(f)
                o=data['content'];v=o['proto']
                if v['common']!=proto['common'] or v['preset']!=proto['preset']:
                    print('Skipped incompatible run:',f)
                    continue
                both=slim+o['items'] if GROUP==1 else o['items']+slim
                if not all(len(q['results'])==5 and q['check']=='OK' for q in both):
                    print('Combined report requires completed, consistent runs in both groups.')
                    continue
                ds=next(q['dataset'] for q in both if q['group']=='ISG2')
                out=base/('Table3_ISG1_ISG2_'+ds+'.xlsx')
                print('Combined:',save_xlsx(out,tables(both,proto,combined=True)),flush=True)
    return items



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sets=inputs()
    parser.add_argument('--dataset',choices=list(sets),default=DEFAULT_SET,help='ISG1 uses the archived T12 instances.')
    parser.add_argument('--pilot',action='store_true',help='Run case 1 only, 30 s per solver, separate folder.')
    parser.add_argument('--seconds',type=float,help='Per-method wall budget. Default 3600, pilot 30.')
    parser.add_argument('--cases',type=int,nargs='+',choices=range(1,11),help='Indices to run. Default all ten.')
    parser.add_argument('--methods',nargs='+',choices=METHODS,help='Optional subset, e.g. BinPack NoMove.')
    parser.add_argument('--policies-only',action='store_true',help='Evaluate both reference policies without a solver license.')
    parser.add_argument('--output',type=Path,default=ROOT/'Results',help='Parent output directory')
    parser.add_argument('--run',help='Fresh ASCII identifier for a new experiment. Existing records resume.')
    parser.add_argument('--plain',action='store_true',help='Diagnostic only: disable fixed-start profiles for Enhanced. Control always runs the general tree.')
    parser.add_argument('--report-only',action='store_true',help='Rebuild reports from saved records. No optimization.')
    args=parser.parse_args()
    if args.seconds is None:args.seconds=30. if args.pilot else 3600.
    if not math.isfinite(args.seconds) or args.seconds<=0:parser.error('Positive time limit required')
    if args.methods and args.policies_only:parser.error('Select either --methods or --policies-only')
    if args.pilot and args.cases and len(args.cases)!=1:parser.error('Pilot accepts one case')
    cases=args.cases or ([1] if args.pilot else list(range(1,11)))
    if len(cases)!=len(set(cases)):parser.error('Repeated case')
    args.run=args.run or ('pilot_ISG1_v5_control' if args.pilot else 'policy_ISG1_v5_control' if args.policies_only else 'main_ISG1_v5_control')
    if not re.fullmatch('[A-Za-z0-9_-]{1,42}',args.run):parser.error('Invalid run ID')
    if args.pilot and args.run=='main':parser.error('Reserve main for the full run')
    if args.plain:args.run+='_plain'
    ds=args.dataset
    todo=set(METHODS[:2] if args.policies_only else (args.methods or METHODS))
    rows=sets[ds]
    base=args.output.resolve()/args.run
    folder=base/f'ISG{GROUP}_{ds}'
    settings=folder/'protocol.json'
    if args.report_only and not settings.is_file():parser.error('No saved results in '+str(folder))
    folder.mkdir(exist_ok=True,parents=True)
    proto=manifest(args,ds)
    new_run=not settings.exists()
    if settings.exists():
        prev=read_json(settings)
        if args.report_only:
            if (prev['data']!=DATA_HASH or prev['dataset']!=ds or prev['group']!=GROUP
                or prev['script']!=proto['script'] or prev['common']['revision']!=proto['common']['revision']):
                parser.error('Different script, dataset or BPC configuration. Rebuild with the original script.')
            proto=prev
        elif proto!=prev:
            parser.error('Run parameters, computer, versions or script differ. Specify --run NEW_NAME. Existing results were preserved.')
    print(f'ISG{GROUP}  {ds}  {args.run} | {proto["common"]["seconds"]:g} s per solver | {base}',flush=True)
    if args.report_only:
        publish(base,folder,rows,proto,True)
        return
    if set(EXACT)&todo:
        if gp is None:parser.error('Install gurobipy or select --policies-only')
        try:
            with solver() as preflight:
                preflight.addVar(vtype='B')
                preflight.optimize()
                if preflight.Status!=GRB.OPTIMAL:raise RuntimeError('Gurobi test failed')
        except gp.GurobiError as exc:
            parser.error('Gurobi license check failed: '+str(exc))
    if new_run:dump(settings,proto)
    bad=False;pending=False;stopped=False
    cached=collect(rows,folder,proto)
    try:
        for n in cases:
            row=rows[n-1]
            I=make_instance(row)
            order=METHODS[:2]+EXACT[(n-1)%3:]+EXACT[:(n-1)%3]
            for name in order:
                if name not in todo:continue
                path=folder/f'{n:02d}_{name}.json'
                prior=cached[n-1]['results'].get(name,{})
                if prior and prior.get('status')!='ERROR':
                    print(f"{cached[n-1]['ID']} {name} | saved {prior['status']}",flush=True)
                    continue
                tag=path.stem
                print(f"{cached[n-1]['ID']} {name} | starting",flush=True)
                try:
                    ans=run_one(I,name,args.seconds,folder,tag,args.plain)
                except Exception as exc:
                    bad=True
                    text=traceback.format_exc()
                    (folder/(tag+'.error.txt')).write_text(text,encoding='utf-8')
                    print(text,flush=True)
                    ans=dict(status='ERROR',method=name,error=str(exc)[:450])
                    if gp and isinstance(exc,gp.GurobiError) and exc.errno in (10009,10010):
                        stopped=True
                record(path,ans,shaobj([proto,row['digest'],name]))
                print(f"  {ans['status']} | UB {ans.get('z')} | LB {ans.get('lb')} | gap {ans.get('gap')} | wall {ans.get('wall',0):.4f} s",flush=True)
                progress=publish(base,folder,rows,proto)
                if progress[n-1]['check'] in ('CONFLICT','REVIEW'):
                    bad=True
                    print('Check bounds and schedule records before using this row!',flush=True)
                if stopped:break
            if stopped:break
    except KeyboardInterrupt:
        pending=True
        print('Interrupted. Saved methods will be reused on restart.',flush=True)
    finally:
        report=publish(base,folder,rows,proto,True)
    print('Completed methods:',sum(len(q['results']) for q in report),'of',len(rows)*5,flush=True)
    if pending:raise SystemExit(130)
    if stopped:print('A Gurobi license covering this model size is required.',flush=True)
    if bad or any(x['check'] in ('ERROR','CONFLICT','REVIEW')for x in report):
        raise SystemExit('Review flagged rows and the error log before using results.')

if __name__=='__main__':
    main()

