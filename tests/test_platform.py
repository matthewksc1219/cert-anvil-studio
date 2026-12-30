#!/usr/bin/env python3
"""CertAnvil Studio 自動化測試：範本包驗證、配速/批改/翻卡邏輯（經 Node 執行引擎函數）、三語齊全、無廣告、匯出剔除 Key、密鑰掃描。"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
fails = []
def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (f" {extra}" if extra and not cond else ""))
    if not cond: fails.append(name)

# 1. 內置範本包結構
m = re.search(r"const BUILTIN_PACKS=(\[.*?\n\]);\nconst OFFICIAL_CATALOG", HTML, re.S)
check("builtin packs extractable", bool(m))
packs = json.loads(m.group(1)) if m else []
check("14 builtin packs", [p["id"] for p in packs] == ["ccna-demo", "az802-demo", "azure-ai-demo", "az900-demo", "az104-demo", "ccna-cybersecurity-demo", "aws-aif-demo", "google-genai-demo", "google-cdl-demo", "blank-template", "aws-clf-demo", "comptia-security-demo", "comptia-network-demo", "itil4-demo"], str([p["id"] for p in packs]))
for p in packs:
    check(f"pack {p['id']} schemaVersion 1.x", str(p.get("schemaVersion", "")).startswith("1."))
    check(f"pack {p['id']} certification+pathway+tags", bool(p.get("certification", {}).get("name")) and "pathway" in p and "tags" in p and "prerequisites" in p and "estimatedHours" in p)
    check(f"pack {p['id']} modules>=1", len(p.get("modules", [])) >= 1)
    for mod in p["modules"]:
        for q in mod.get("questions", []):
            ans = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
            check(f"q {q['id']} answer in range", all(0 <= a < len(q["options"]) for a in ans) and len(q["options"]) >= 2)
            check(f"q {q['id']} labelled original", "自創練習題" in q["q"])
            check(f"q {q['id']} type valid", q.get("type", "single") in {"single", "multi", "yesno", "case", "ordering"})
    # samples 同步
    sample = json.loads((ROOT / f"samples/{p['id']}.pack.json").read_text(encoding="utf-8"))
    check(f"sample {p['id']} in sync", sample["id"] == p["id"] and len(sample["modules"]) == len(p["modules"]))

# 2. JSON Schema 檔存在且合法
schema = json.loads((ROOT / "template-pack.schema.json").read_text(encoding="utf-8"))
check("json schema valid + requires schemaVersion", "schemaVersion" in schema["required"])

# 2b. v1.1 examFormat / Academy Format / 官方目錄
for p in packs:
    check(f"pack {p['id']} schema 1.1", p.get("schemaVersion") == "1.1")
    check(f"pack {p['id']} examFormat+toolbox+mockExams", "examFormat" in p and "toolbox" in p and len(p.get("mockExams", [])) == 3)
    qs = [q for mod in p["modules"] for q in mod.get("questions", [])]
    cards = sum(len(mod.get("cards", [])) for mod in p["modules"]) + len(p.get("flashcards", []))
    if p["id"] != "blank-template":
        check(f"pack {p['id']} modules>=3", len(p["modules"]) >= 3)
        check(f"pack {p['id']} cards>=6", cards >= 6, str(cards))
        check(f"pack {p['id']} each module >=2 questions", all(len(mod.get("questions", [])) >= 2 for mod in p["modules"]))
az802 = next(p for p in packs if p["id"] == "az802-demo")
check("az802 10 modules academy demo", len(az802["modules"]) == 10 and all("tabs" in m for m in az802["modules"]))
check("az802 five-layer demo questions", any(q.get("explanationLayers") for m in az802["modules"] for q in m["questions"]))
types_seen = {q.get("type", "single") for p in packs for m in p["modules"] for q in m.get("questions", [])}
check("all 5 question types present", types_seen >= {"single", "multi", "yesno", "case", "ordering"}, str(types_seen))
mc = re.search(r"const OFFICIAL_CATALOG=(\[.*\]);\nconst AGENT_CATALOG", HTML, re.S)
check("official catalog extractable", bool(mc))
catalog = json.loads(mc.group(1)) if mc else []
check("catalog >=15 exams", len(catalog) >= 15, str(len(catalog)))
check("catalog verified dates", all(c.get("verified") in ("2026-12-19", "2026-12-23", "2026-12-30") for c in catalog) and any(c.get("id") == "ccna-cybersecurity" and c.get("verified") == "2026-12-30" for c in catalog))
check("catalog unverified labelled", any("未核實" in str(c.get("duration")) for c in catalog))
check("catalog disclaimer i18n", "catalogDisclaimer" in HTML)
for marker in ["view-toolbox", "view-catalog", "pacebar", "renderToolbox", "renderCatalog", "blueprintReport", "examFormatOf"]:
    check(f"academy marker: {marker}", marker in HTML)
check("schema 1.1 examFormat in json schema", "examFormat" in schema["properties"] and "toolbox" in schema["properties"])

# 3. 三語字串齊全
m2 = re.search(r"const I18N=(\{.*\});\s+const BUILTIN_PACKS", HTML, re.S)
check("i18n extractable", bool(m2))
i18n = json.loads(m2.group(1)) if m2 else {}
langs = list(i18n.keys())
check("3 languages", langs == ["zh-Hant", "zh-Hans", "en"], str(langs))
if len(langs) == 3:
    base = set(i18n["zh-Hant"].keys())
    for lang in langs[1:]:
        check(f"i18n {lang} keys == zh-Hant ({len(base)})", set(i18n[lang].keys()) == base,
              str(base ^ set(i18n[lang].keys())))
    check("i18n no empty strings", all(v.strip() for lang in langs for v in i18n[lang].values()))

# 4. 無廣告：唔可以有廣告位/去廣告開關字眼
for bad in ["adsense", "ad-slot", "廣告位", "去廣告", "remove ads", "sponsored"]:
    check(f"no ads marker: {bad}", bad.lower() not in HTML.lower())
check("no-ads statement present", "全站無廣告" in HTML)

# 5. 引擎邏輯（Node 執行抽取函數：validatePack / pacing 公式 / 翻卡間隔 / 匯出剔除 Key）
node_test = r"""
const fs=require('fs');const html=fs.readFileSync(process.argv[1],'utf8');
const script=html.match(/<script>([\s\S]*)<\/script>/)[1];
// stub browser globals
global.localStorage={_:{},getItem(k){return this._[k]||null},setItem(k,v){this._[k]=v},removeItem(k){delete this._[k]}};
global.sessionStorage=global.localStorage;
global.document={querySelector:()=>({style:{},classList:{toggle(){}},setAttribute(){},addEventListener(){}}),querySelectorAll:()=>[],documentElement:{style:{setProperty(){}}},body:{classList:{toggle(){}}}};
global.window={addEventListener(){},scrollTo(){}};global.navigator={};global.location={search:'',protocol:'file:'};
const cut=script.split('$$("nav.tabs button").forEach(b=>b.onclick')[0];
eval(cut.replace('"use strict";','').replace(/^(const|let) /gm,'global.'));
let ok=0,fail=0;const T=(n,c)=>{console.log((c?'PASS ':'FAIL ')+n);c?ok++:fail++};
// validatePack
T('validate good pack', validatePack(BUILTIN_PACKS[0]).length===0);
T('validate missing schemaVersion', validatePack({id:'x',name:'x',certification:{name:'x'},modules:[{id:'a',title:'a'}]}).length>0);
T('validate bad major version', validatePack({...BUILTIN_PACKS[0],schemaVersion:'2.0'}).length>0);
T('validate answer out of range', validatePack({schemaVersion:'1.0',id:'x',name:'x',certification:{name:'x'},modules:[{id:'a',title:'a',questions:[{id:'q',q:'q',options:['a','b'],answer:5}]}]}).length>0);
T('validate non-object', validatePack(null).length>0);
T('validate empty modules', validatePack({schemaVersion:'1.0',id:'x',name:'x',certification:{name:'x'},modules:[]}).length>0);
// pacing
S.examDate=addDays(todayStr(),60);S.dailyMinutes=120;T('pacing ok far date', pacing().status==='ok');
S.examDate=addDays(todayStr(),2);S.dailyMinutes=30;T('pacing tight near date', pacing().status==='tight');
S.examDate='';T('pacing nodate', pacing().status==='nodate');
// mock grading + wrong book
S.packId='ccna-demo';const qs=allQuestions();mock={qs:qs.slice(0,3),i:0,picked:{0:qs[0].answer,1:(qs[1].answer+1)%qs[1].options.length},left:60,result:null};
global.render=()=>{};submitMock();
T('mock grading right=1/3', mock.result.right===1&&mock.result.total===3);
T('mock wrong book has 2', Object.keys(prog().wrong).length===2);
T('mock error breakdown time>=1', mock.result.errors.time>=1);
// flashcards SRS due
const pr=prog();const cards=allCards();pr.cards[cards[0].id]={step:2,due:addDays(todayStr(),7)};
T('future card not due', !dueCards().some(c=>c.id===cards[0].id));
T('new cards due', dueCards().length===cards.length-1);
// mastery/readiness bounds
T('readiness 0-100', readiness()>=0&&readiness()<=100);
// export strips keys
S.agents=[{provider:'groq',baseUrl:'https://x',model:'m',remember:true}];
const exp=JSON.stringify(exportProgressData());
T('export has no api key field', !/apiKey|"key"\s*:/.test(exp));
T('export has progress+schemaVersion', exp.includes('"progress"')&&exp.includes('"schemaVersion"'));
// v1.1: question types + examFormat + blueprint + old pack compat
T('isCorrect multi', isCorrect({type:'multi',options:['a','b','c'],answer:[0,2]},[2,0])&&!isCorrect({type:'multi',options:['a','b','c'],answer:[0,2]},[0]));
T('isCorrect ordering', isCorrect({type:'ordering',options:['a','b','c'],answer:[2,0,1]},[2,0,1])&&!isCorrect({type:'ordering',options:['a','b','c'],answer:[2,0,1]},[0,2,1]));
T('isCorrect yesno/case', isCorrect({type:'yesno',options:['Yes','No'],answer:1},1)&&isCorrect({type:'case',scenario:'s',options:['a','b'],answer:0},0));
T('validate old 1.0 pack no examFormat', validatePack({schemaVersion:'1.0',id:'old',name:'old',certification:{name:'x'},modules:[{id:'a',title:'a',questions:[{id:'q',q:'q',options:['a','b'],answer:0}]}]}).length===0);
T('validate bad examFormat duration', validatePack({schemaVersion:'1.1',id:'x',name:'x',certification:{name:'x'},examFormat:{durationMinutes:-5},modules:[{id:'a',title:'a'}]}).length>0);
T('validate bad blueprint', validatePack({schemaVersion:'1.1',id:'x',name:'x',certification:{name:'x'},examFormat:{blueprint:[{domain:'d'}]},modules:[{id:'a',title:'a'}]}).length>0);
T('validate ordering dup answer', validatePack({schemaVersion:'1.1',id:'x',name:'x',certification:{name:'x'},modules:[{id:'a',title:'a',questions:[{id:'q',q:'q',type:'ordering',options:['a','b'],answer:[0,0]}]}]}).length>0);
T('validate multi ok', validatePack({schemaVersion:'1.1',id:'x',name:'x',certification:{name:'x'},modules:[{id:'a',title:'a',questions:[{id:'q',q:'q',type:'multi',options:['a','b','c'],answer:[0,2]}]}]}).length===0);
S.packId='aws-aif-demo';const ef=examFormatOf();T('examFormat aws aif 90/65', ef.durationMinutes===90&&ef.questionCount===65);
S.packId='blank-template';T('examFormat defaults no crash', examFormatOf().durationMinutes>0);
S.packId='az802-demo';const bqs=allQuestions().slice(0,4);const brep=blueprintReport(bqs,{0:bqs[0].answer});
T('blueprint report domains', brep.domains.length>=1&&brep.domains[0].total>=1);
const pd=paceBarData();T('pacebar completion 0-100', pd.completion>=0&&pd.completion<=100&&!!pd.light);
T('catalog 15 entries', OFFICIAL_CATALOG.length===15);
T('all packs validate', BUILTIN_PACKS.every(p=>validatePack(p).length===0));
// guess provider
// v1.5 labs zone
S.packId='az802-demo';T('labs az802 resources>=6', LAB_RESOURCES['az802-demo'].length>=6);
T('labs cmd az802>=10 ccna>=10', CMD_TASKS['az802-demo'].length>=10&&CMD_TASKS['ccna-demo'].length>=10);
T('labs trouble>=6 azure>=4', Object.values(TROUBLE_SIMS).flat().length>=6&&AZURE_SIMS.length>=4);
T('labs other pack empty', labTotals().total>0);S.packId='az104-demo';T('labs az104 coming soon total 0', labTotals().total===0);S.packId='az802-demo';
T('checkCmd powershell', checkCmd(CMD_TASKS['az802-demo'][0],'Get-ADUser -Filter *')&&!checkCmd(CMD_TASKS['az802-demo'][0],'rm -rf /'));
T('checkCmd ios abbrev', checkCmd(CMD_TASKS['ccna-demo'][0],'sh ip int br'));
const sc=subnetCalc('192.168.1.130',26);T('subnet /26', sc.network==='192.168.1.128'&&sc.broadcast==='192.168.1.191'&&sc.mask==='255.255.255.192'&&sc.hosts===62);
T('lab mastery ratio null other module', (()=>{S.packId='az104-demo';const r=labModuleRatio('x');S.packId='az802-demo';return r===null})());
prog().labsDone['cmd-az-1']=true;T('lab ratio counts done', labModuleRatio('adds')>0);
T('guess groq key', guessProvider('gsk_abc')==='groq');
T('guess anthropic key', guessProvider('sk-ant-abc')==='anthropic');
console.log(`NODE ${ok} passed, ${fail} failed`);process.exit(fail?1:0);
"""
r = subprocess.run(["node", "-e", node_test, str(ROOT / "index.html")], capture_output=True, text=True)
print(r.stdout, end="")
if r.returncode != 0:
    print(r.stderr[-2000:])
check("node engine logic tests", r.returncode == 0)

# 5b. v1.5 實操專區標記
for marker in ["view-labs", "renderLabs", "LAB_RESOURCES", "CMD_TASKS", "TROUBLE_SIMS", "AZURE_SIMS", "subnetCalc", "tabLabs"]:
    check(f"labs marker: {marker}", marker in HTML)
check("labs verified date present", HTML.count("2026-12-30") >= 3)

# 6. 整合介面存在
for marker in ["certanvil:load-pack", "certanvil:get-progress", "certanvil:handoff-pack", 'URLSearchParams']:
    check(f"integration: {marker}", marker in HTML)

# 7. PWA
manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
check("manifest icons 192+512", {i["sizes"] for i in manifest["icons"]} >= {"192x192", "512x512"})
check("sw.js exists", (ROOT / "sw.js").exists())
for f in ["assets/icon.svg", "assets/icon-192.png", "assets/icon-512.png", "docs/TEMPLATE_PACK_SCHEMA.md",
          "docs/INTEGRATION.md", "docs/PRODUCT_COMPARISON.md", "docs/ACADEMY_FORMAT.md", "docs/EXAM_ROADMAP.md", "docs/LAB_RESOURCES.md", "README.md", "CHANGELOG.md", "LICENSE",
          ".github/workflows/build.yml", "scripts/automate.py"]:
    check(f"file {f}", (ROOT / f).exists())

# 8. 密鑰掃描（全部文字檔）
secret_re = re.compile(r"(sk-[A-Za-z0-9]{20,}|gsk_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
hits = []
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in {".html", ".md", ".json", ".py", ".yml", ".js", ".webmanifest", ".svg", ".txt"} and "dist" not in path.parts:
        if secret_re.search(path.read_text(encoding="utf-8", errors="ignore")):
            hits.append(str(path.relative_to(ROOT)))
check("secret scan clean", not hits, str(hits))

print(f"\n{'ALL TESTS PASSED' if not fails else 'FAILURES: ' + str(fails)}")
sys.exit(1 if fails else 0)
