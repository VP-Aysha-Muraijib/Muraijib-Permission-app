# -*- coding: utf-8 -*-
BASE='/tmp/claude-0/-home-user-Muraijib-Permission-app/8f6a88b6-523b-54a7-a25d-16b0f2fb94db/scratchpad'
ns={}; exec(compile(open(BASE+'/build_platform.py',encoding='utf-8').read(),'bp','exec'),ns)
CSS=ns['CSS']; form=ns['form']; hdr4=ns['hdr4']; th=ns['th']; ce=ns['ce']; note=ns['note']
FONT=open(BASE+'/gf_embedded.css',encoding='utf-8').read()

# (اسم المناوبة/اليوم والتاريخ، [سيارات]، [باصات])
ROWS=[("الأربعاء","2026/12/09",["ثمنة المحرمي"],["أمامة الفيالي"]),
      ("الخميس","2026/12/10",["Robyn"],["Sheeja"])]

hd=('<tr>'+th("اسم المناوبة","w1")+th("نوع المناوبة","w2")+th("اسم المعلمة")+th("التوقيع")+'</tr>')
rows=""
for day,date,cars,buses in ROWS:
    shift=f'<div class="shift"><b>يوم {day}</b><span class="dt">{date}</span></div>'
    total=len(cars)+len(buses)
    first=True
    for grp,lst in [("السيارات الخاصة",cars),("الباصات",buses)]:
        for j,nm in enumerate(lst):
            tds=""
            if first:
                tds+=f'<td class="subj2" rowspan="{total}">{shift}</td>'; first=False
            if j==0:
                tds+=f'<td class="typ" rowspan="{len(lst)}">{grp}</td>'
            tds+=f'<td class="nm">{nm}</td>{ce()}'
            rows+=f'<tr>{tds}</tr>'
main=f'<table class="t duty">{hd}{rows}</table>'

foot=('<table class="t"><tr>'+th("منسّقة المناوبة")+th("التوقيع")+th("اعتماد / مديرة المدرسة")+th("التوقيع")+'</tr>'
      f'<tr>{ce()}{ce()}<td class="ctr">د. اليازية نخيرة الظاهري</td>{ce()}</tr></table>')

def tblock(title,items):
    lis="".join(f'<li>{t}</li>' for t in items)
    return f'<div class="tblock"><div class="tband">{title}</div><ul class="tlist">{lis}</ul></div>'

TASKS=('<div class="tasksttl">مهام المناوبات</div>'
 +tblock("مهام المناوبة الإدارية",[
     "الإشراف العام للمناوبات والتأكد من تواجدهن في الأماكن المحددة.",
     "التواجد مع مناوبة طالبات السيارات إلى خروج جميع الطالبات."])
 +tblock("مهام مناوبة السيارات (تواجد معلمة الرياضة عند السيارات)",[
     "التواجد الساعة 7:30 صباحاً في الاستقبال وتوجيه الطالبات في حال المخالفات على الزي المدرسي أو المكياج.",
     "استقبال أولياء الأمور وتوجيههم للشخص المعني.",
     "توجيه أولياء الأمور آخر الدوام وعدم تجمّعهم أمام الباب.",
     "التواجد في المدرسة نهاية الدوام إلى خروج جميع الطالبات."])
 +tblock("مهام مناوبة الباصات (تواجد معلمة الرياضة عند الباصات)",[
     "التواجد الساعة 7:30 صباحاً عند بوابة ممر ثامن وتوجيه الطالبات في حال المخالفات على الزي أو المكياج.",
     "التواجد في المدرسة نهاية الدوام في الساحة إلى خروج جميع الطالبات إلى الباصات."]))

body=(hdr4()+main+TASKS+foot)
sec=form("","جدول مناوبة السيارات الخاصة والباصات","فترة اختبارات نهاية الفصل الدراسي الأول · 2026/2027",body)
i=sec.index('<div class="sheet">'); sheet=sec[i:].rsplit('</section>',1)[0].rstrip()

EXTRA="""
@page{size:A4 portrait;margin:10mm}
html,body{background:#fff}body{margin:0;padding:0}
.sheet{box-shadow:none;border-radius:0;padding:0;margin:0}
[contenteditable]{outline:none}.no-print{display:none!important}
table.duty td{height:54px;vertical-align:middle;padding:8px}
table.duty td.subj2{background:#5E9A78;color:#fff;text-align:center;width:150px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
table.duty td.subj2 .shift b{font-family:'Cairo','Tajawal',sans-serif;font-size:15px;display:block}
table.duty td.subj2 .shift .dt{display:block;font-size:12px;margin-top:4px;opacity:.9}
table.duty td.typ{background:#F0F6F2;font-weight:800;color:#2E4A3C;text-align:center;width:120px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
table.duty td.nm{font-weight:700;font-size:14px;text-align:center}
td.ctr{text-align:center;font-weight:700;vertical-align:middle}
.tasksttl{font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:17px;color:#2E4A3C;margin:14px 0 8px;text-align:center}
.tblock{margin:9px 0;break-inside:avoid}
.tband{background:#5E9A78;color:#fff;font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:13.5px;padding:7px 13px;border-radius:7px 7px 0 0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.tlist{list-style:none;margin:0;padding:8px 16px;border:1px solid #DDE6E0;border-top:none;border-radius:0 0 7px 7px}
.tlist li{position:relative;padding:3px 18px 3px 0;font-size:12.5px;line-height:1.6;color:#333}
.tlist li::before{content:\"\";position:absolute;right:4px;top:12px;width:6px;height:6px;border-radius:50%;background:#5E9A78;-webkit-print-color-adjust:exact;print-color-adjust:exact}
"""
doc=f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="UTF-8"><style>{FONT}\n{CSS}\n{EXTRA}</style></head><body>{sheet}</body></html>'
open(BASE+'/duty.html','w',encoding='utf-8').write(doc)
print('ok rows',len(ROWS))
