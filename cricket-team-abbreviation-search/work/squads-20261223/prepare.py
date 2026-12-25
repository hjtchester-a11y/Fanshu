import json, re, collections, html
from pathlib import Path
import openpyxl
root=Path(__file__).parent
source='/Users/chester/Documents/squads.xlsx'
rows=list(openpyxl.load_workbook(source).active.values)
existing=collections.defaultdict(set)
for r in rows[1:]:
    if r[2] and str(r[1]).casefold()!=str(r[2]).casefold():existing[str(r[1]).strip().casefold()].add(r[2])
prior_data=json.load(open(root.parent.parent/'.tmp-squads-artifact/dec09_plan.json'))
prior={r[1]:r for r in prior_data['audit']}
pending={r[0] for r in json.loads((root/'pending.json').read_text())}
sources=json.loads((root/'sources.json').read_text())
byurl={r['url']:r for r in sources}
norm=lambda x:re.sub(r'\s+',' ',str(x or '').replace('&',' and ').strip()).casefold()
byname=collections.defaultdict(list)
for r in sources:
    if r.get('status')!=200:continue
    for n,c in r['pairs']:
        n=n.replace('&a;','&').replace('&s;',"'")
        c=c.replace('&a;','&').replace('&s;',"'")
        byname[norm(n)].append((c,r['url'],n))
candidates=json.loads((root/'candidates.json').read_text())
own=collections.defaultdict(list)
for row,id,n,u in candidates:own[row].append(u)
def infer(n):
    tokens=re.findall(r'[A-Za-z0-9]+(?:\.[0-9]+)?',n)
    if len(tokens)==1:
        t=tokens[0]
        return t.upper() if len(t)<=4 or t.isupper() or any(c.isdigit() for c in t) else t[:3].upper()
    suffix=[]
    while tokens and re.fullmatch(r'W|Women|U\d{1,2}|XI|X1|cyber|\d+',tokens[-1],re.I):suffix.insert(0,tokens.pop().upper())
    al=bool(tokens and tokens[0].lower()=='al')
    if al:tokens=tokens[1:]
    code=''.join(t.upper() if (t.isupper() and len(t)<=4) or t.isdigit() else t[0].upper() for t in tokens)
    if len(code)==1 and tokens:code=tokens[0][:3].upper()
    if al:code='Al '+code
    return code+(' 短名' if not code else '')+('-'+'-'.join(suffix) if suffix else '')
audit=[];updates=[]
for i,r in enumerate(rows[1:],2):
    id,n,old=r[:3];p=prior.get(str(id))
    if p and norm(p[2])!=norm(n):p=None
    if i not in pending and not p and norm(n) not in byname:continue
    new=old;status='现有简称，未核实';typ='existing short name';confidence='unverified';url='';notes='';source_name='';source_code='';checked='2026-12-23'
    records=byname.get(norm(n),[])
    # Prefer the dedicated profile belonging to the requested team.
    direct=[x for x in records if x[1] in own[i]]
    crex=direct or [x for x in records if 'crex.com/' in x[1]]
    cb=[x for x in records if 'cricbuzz.com/' in x[1]]
    chosen=crex or cb
    codes={x[0] for x in chosen}
    if len(codes)==1:
        new,url,source_name=chosen[0];status='来源已核实';typ='site or feed code';confidence='medium';source_code=new
        notes='可访问页面含明确的球队名称及简称字段。表格未提供赛事或赛季，按完整队名匹配。'
        alternatives=sorted({c for c,u,_ in records if c!=new})
        if alternatives:notes+=' 其他来源代码 '+', '.join(alternatives)+'。按 CREX、Cricbuzz 顺序选择。'
        if str(old)!=new:notes+=' 原值 '+str(old)+'。'
    else:
        if p:
            if '推' in p[6]:status='推断、未核实';typ='inferred short name';confidence='low';notes='沿用按 ID 和队名匹配的历史推断值。'
            elif '已核实' in p[6]:
                status='历史来源已核实，本次未确认';typ=p[7];confidence=p[13];url=p[11];checked=p[12];notes='保留历史核验结果，本次未取得唯一对应的当前代码。'
        incomplete=not old or norm(n)==norm(old)
        if status=='推断、未核实' and re.match(r'^Al\s',str(n),re.I):new=infer(str(n))
        if incomplete and (len(str(n).split())>1 or len(str(n))>4):
            # A previously published full-name code remains valid until contradicted.
            if not (p and '已核实' in p[6] and p[4]==old):
                new=infer(str(n));status='推断、未核实';typ='inferred short name';confidence='low';notes='用户已允许推断。多词取词首字母，保留数字和队伍后缀，Al 前缀保留。单词取前三字母，已有字母代码保留。'
                known=existing[str(n).strip().casefold()]
                if len(known)==1 and not re.match(r'^Al\s',str(n),re.I):
                    new=next(iter(known));notes='未取得唯一适用来源代码，复用表内同名球队唯一现有简称，仍标为推断、未核实。'
        if len(codes)>1:notes+=' 同名记录出现多个来源代码，因赛事上下文缺失而保留或推断，未认定匹配。'
    lookup=[]
    for u in own[i]:
        s=byurl.get(u,{})
        lookup.append(u+' '+('HTTP '+str(s['status']) if 'status' in s else s.get('error','未读取')))
    if not lookup:lookup.append('CREX 当前球队目录未找到精确队名页面。')
    if status!='来源已核实':
        lookup.append('Cricbuzz 国内、联赛、女子、国际目录未取得可用的唯一球队代码。')
        lookup.append('网页搜索工具 HTTP 404。CricHeroes 和 FanCode 首页仅作补充检查，不等于已检索所有赛事。')
    if new!=old:updates.append({'row':i,'id':str(id),'name':n,'old':old,'code':new,'status':status})
    audit.append([i,str(id),n,old,new,'已更新' if new!=old else '保留',status,typ,'未提供' if not p else p[8] or '未提供','未提供',source_name,source_code,url,checked,confidence,' '.join(lookup),notes])
headers=['原表行号','ID','FullName','原 ShortName','更新后 ShortName','操作','核验状态','代码类型','赛事或上下文','国家或地区','来源队名','来源代码','来源 URL','核验日期','置信度','本次查询结果','备注']
after={u['row']:u['code'] for u in updates}
groups=collections.defaultdict(set)
for i,r in enumerate(rows[1:],2):groups[str(r[1]).strip().casefold()].add(after.get(i,r[2]))
for r in audit:
    vals=groups[str(r[2]).strip().casefold()]
    if len(vals)>1:r[-1]+=' 表内同名存在多个简称 '+', '.join(sorted(vals))+'。赛事上下文缺失，未强行统一。'
plan={'source':source,'sheet':'Sheet1','maxrow':len(rows),'updates':updates,'audit':[headers]+audit,'summary':dict(collections.Counter(r[6] for r in audit))}
(root/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2))
print(json.dumps({'updates':len(updates),'summary':plan['summary'],'sample':updates[:30]},ensure_ascii=False,indent=2))
