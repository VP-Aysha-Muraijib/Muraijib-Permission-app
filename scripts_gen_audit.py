# -*- coding: utf-8 -*-
BASE='/tmp/claude-0/-home-user-Muraijib-Permission-app/8f6a88b6-523b-54a7-a25d-16b0f2fb94db/scratchpad'
ns={}; exec(compile(open(BASE+'/build_platform.py',encoding='utf-8').read(),'bp','exec'),ns)
CSS=ns['CSS']; form=ns['form']; hdr4=ns['hdr4']; th=ns['th']; ce=ns['ce']; note=ns['note']
FONT=open(BASE+'/gf_embedded.css',encoding='utf-8').read()

AUDIT=[("اللغة الإنجليزية",["هيبة غابري","حكيمة","جيهان","أماني الجعيدي"]),
       ("الرياضيات",["حصة السبوسي","حصة الأحبابي","سهيلة الكتبي","أمل القبيسي","دعاء"]),
       ("العلوم",["مريم خليفة الدرمكي","جميلة الكعبي","صفية الهاشمي","موزة مضاوي","العنود البريكي"]),
       ("اللغة العربية",["زلفة الظاهري","مريم العتيبة","ثمنة المحرمي","حمدة الظاهري"])]

def ce(): return '<td class="e"></td>'
hd=('<tr>'+th("المادة","subjh")+th("م","wn")+th("اسم المدقِّقة","nmh")+th("الصف","clsh")+th("عدد المغلفات","numh")+th("عدد الأوراق","numh")+th("التوقيع","sigh")+th("تاريخ التدقيق","dateh")+'</tr>')
rows=""
for subj,names in AUDIT:
    for j,nm in enumerate(names):
        if j==0:
            rows+=f'<tr><td class="subj" rowspan="{len(names)}">{subj}</td><td class="cm">1</td><td class="nm">{nm}</td>{ce()}{ce()}{ce()}{ce()}{ce()}</tr>'
        else:
            rows+=f'<tr><td class="cm">{j+1}</td><td class="nm">{nm}</td>{ce()}{ce()}{ce()}{ce()}{ce()}</tr>'
main=f'<table class="t audit">{hd}{rows}</table>'

foot=('<table class="t"><tr>'+th("منسّقة التدقيق")+th("التوقيع")+th("اعتماد / مديرة المدرسة")+th("التوقيع")+'</tr>'
      f'<tr>{ce()}{ce()}<td class="ctr">د. اليازية نخيرة الظاهري</td>{ce()}</tr></table>')

body=(hdr4()+main
      +note("يقتصر التدقيق على مراجعة صحّة <b>جمع الدرجات في الورقة الامتحانية الورقية فقط</b> (دون النظام الإلكتروني)، "
            "والتأكد من دقّة المجموع الكلّي ومطابقته لمجموع درجات الأسئلة على الورقة، وتوثيق أي ملاحظة قبل اعتماد النتائج.")
      +foot)
sec=form("","جدول تدقيق جمع الدرجات في الورقة الامتحانية","الورقي فقط (دون الإلكتروني) · اختبارات نهاية الفصل الدراسي الأول · 2026/2027",body)
i=sec.index('<div class="sheet">'); sheet=sec[i:].rsplit('</section>',1)[0].rstrip()

EXTRA="""
@page{size:A4 portrait;margin:8mm}
html,body{background:#fff}body{margin:0;padding:0}
.sheet{box-shadow:none;border-radius:0;padding:0;margin:0}
[contenteditable]{outline:none}.no-print{display:none!important}
table.audit{font-size:11px;table-layout:fixed}
table.audit th{font-size:10.5px;padding:7px 3px;line-height:1.25}
table.audit td{height:33px;padding:3px 4px;vertical-align:middle}
table.audit td.subj{width:82px;background:#5E9A78;color:#fff;font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:13px;text-align:center;vertical-align:middle;line-height:1.3;-webkit-print-color-adjust:exact;print-color-adjust:exact}
table.audit th.subjh{width:82px}
table.audit td.nm{width:190px;font-weight:700;text-align:center;font-size:12px;white-space:nowrap}
table.audit th.nmh{width:190px}
table.audit th.wn,table.audit td.cm{width:34px;font-weight:700;text-align:center}
table.audit th.clsh{width:58px}
table.audit th.numh{width:76px}
table.audit th.dateh{width:92px}
/* تظليل خفيف متناوب لتتبّع السطر أفقياً */
table.audit tr:nth-child(even) td:not(.subj){background:#F4F8F5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
td.ctr{text-align:center;font-weight:700}
"""
doc=f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="UTF-8"><style>{FONT}\n{CSS}\n{EXTRA}</style></head><body>{sheet}</body></html>'
open(BASE+'/audit.html','w',encoding='utf-8').write(doc)
print('ok subjects',len(AUDIT),'auditors',sum(len(n) for _,n in AUDIT))
