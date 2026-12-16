# -*- coding: utf-8 -*-
import json, html as _h, sys
BASE='/tmp/claude-0/-home-user-Muraijib-Permission-app/8f6a88b6-523b-54a7-a25d-16b0f2fb94db/scratchpad'
SRC=sys.argv[1] if len(sys.argv)>1 else BASE+'/makeup.json'
OUT=sys.argv[2] if len(sys.argv)>2 else BASE+'/makeup.html'
d=json.load(open(SRC,encoding='utf-8'))
FONT=open(BASE+'/gf_embedded.css',encoding='utf-8').read()
CORNER=open(BASE+'/corner_uri.txt',encoding='utf-8').read().strip()
SCHOOL="مدرسة مريجب — حلقة ثانية"; SCHOOL_EN="Muraijib School — Cycle 2"
YEAR="2026 / 2027"
BLANK=d.get('blank_rows',0)
MODE=d.get('mode','both')               # 'both' | 'electronic'
GROUP=d.get('group')                    # {"ar":..,"en":..}

def e(x): return _h.escape(str(x) if x is not None else "")
def th(cls,ar,en): return f'<th class="{cls}"><span class="ar">{ar}</span><span class="en">{en}</span></th>'

def exam_type_cell():
    if MODE=='electronic':
        return '<span class="ar">إلكتروني فقط</span><span class="en">Electronic Only</span>'
    if MODE=='grades':
        return '<span class="ar">ورقي (اختبار كتابي)</span><span class="en">Paper (Written Exam)</span>'
    return '<span class="ar">ورقي + إلكتروني للتصحيح</span><span class="en">Paper + Electronic (Correction)</span>'

def sess_tbl(s):
    heads=(th('','العام الدراسي','Academic Year')+th('','المدرسة','School')+
           th('','اليوم والتاريخ','Day &amp; Date')+th('','المادة','Subject')+th('','نوع الاختبار','Exam Type'))
    daytxt=f'{e(s.get("day",""))}'
    if s.get("day_en"): daytxt+=f'<span class="en">{e(s["day_en"])}</span>'
    if s.get("date"):   daytxt+=f'<span class="en">{e(s["date"])}</span>'
    subjtxt=f'<span class="ar">{e(s.get("subject",""))}</span>'
    if s.get("subject_en"): subjtxt+=f'<span class="en">{e(s["subject_en"])}</span>'
    return (f'<table class="t sess"><tr>{heads}</tr>'
            f'<tr><td>{YEAR}</td>'
            f'<td><span class="ar">{SCHOOL}</span><span class="en">{SCHOOL_EN}</span></td>'
            f'<td>{daytxt}</td>'
            f'<td>{subjtxt}</td>'
            f'<td>{exam_type_cell()}</td>'
            f'</tr></table>')

def sig_heads():
    if MODE=='electronic':
        return th('c-sig','توقيع الاختبار الإلكتروني','Electronic Exam Signature')
    if MODE=='grades':
        return (th('c-mark','الدرجة (من 100)','Mark (out of 100)')
                +th('c-csig','توقيع المصحِّحة','Marker Signature'))
    return (th('c-sig','توقيع الاختبار الورقي','Paper Exam Signature')
            +th('c-sig','توقيع التصحيح الإلكتروني','Electronic Correction Signature'))

def sig_cells():
    if MODE=='electronic': return '<td class="sig"></td>'
    if MODE=='grades':     return '<td class="sig mark"></td><td class="sig"></td>'
    return '<td class="sig"></td><td class="sig"></td>'

def namecell(ar,en):
    return f'<span class="ar">{e(ar)}</span>' + (f'<span class="en">{e(en)}</span>' if en else '')

def daycell(r):
    return f'<span class="ar">{e(r.get("day",""))}</span>' + (f'<span class="en">{e(r.get("date",""))}</span>' if r.get("date") else '')

def hall_tbl(s):
    combined=s.get('combined')
    head='<tr>'+th('c-no','م','No.')+th('c-name','اسم الطالبة','Student Name')+th('c-grade','الصف','Grade')
    if combined: head+=th('c-day','اليوم والتاريخ','Day &amp; Date')+th('c-subj','المادة','Subject')
    else:        head+=th('c-num','الرقم','No.')
    head+=sig_heads()+'</tr>'
    body=[]
    if combined:
        rws=s.get('rows',[]) or []
        for i,r in enumerate(rws):
            body.append(f'<tr><td class="c-no">{i+1}</td><td class="nm">{namecell(r.get("ar",""),r.get("en",""))}</td>'
                        f'<td class="c-grade">{e(r.get("grade",""))}</td>'
                        f'<td class="c-day">{daycell(r)}</td>'
                        f'<td class="c-subj">{namecell(r.get("subject",""),r.get("subject_en",""))}</td>'
                        f'{sig_cells()}</tr>')
    else:
        studs=s.get('students',[]) or []
        n=max(len(studs),BLANK)
        for i in range(n):
            st=studs[i] if i<len(studs) else {}
            body.append(f'<tr><td class="c-no">{i+1}</td><td class="nm">{namecell(st.get("ar",""),st.get("en",""))}</td>'
                        f'<td class="c-grade">{e(st.get("grade",""))}</td>'
                        f'<td class="c-num">{e(st.get("no",""))}</td>'
                        f'{sig_cells()}</tr>')
    return f'<table class="t htbl">{head}{"".join(body)}</table>'

def note():
    if MODE=='electronic':
        return ('<div class="note">اختبار إلكتروني فقط لطالبات التعلم عن بُعد — توقّع الطالبة في خانة «الاختبار الإلكتروني» عند أدائها الاختبار إلكترونياً بعلم إشراف الدور.'
                '<span class="en">Electronic exam only for distance-learning students — the student signs under “Electronic Exam” upon sitting the test electronically, with the session supervisor’s knowledge.</span></div>')
    if MODE=='grades':
        return ('<div class="note">تُرصد درجة الاختبار التعويضي الورقي (الكتابي) من 100 في الخانة المقابلة لكل طالبة، وتوقّع المصحِّحة بجانبها اعتماداً للدرجة — بعلم إشراف الدور.'
                '<span class="en">The paper (written) makeup exam mark is recorded out of 100 beside each student, and the marker signs next to it to certify the mark — with the session supervisor’s knowledge.</span></div>')
    return ('<div class="note">توقّع الطالبة في خانة «الاختبار الورقي» عند جلوسها للاختبار التعويضي الورقي، '
            'ثم توقّع في خانة «التصحيح الإلكتروني» عند حضورها جلسة إدخال/تصحيح إجابتها إلكترونياً — بعلم إشراف الدور.'
            '<span class="en">The student signs under “Paper Exam” when sitting the paper makeup test, and signs again under '
            '“Electronic Correction” when attending the electronic entry/correction session — with the session supervisor’s knowledge.</span></div>')

def foot():
    return ('<div class="sgrid">'
            '<div class="scell"><span class="slbl">عدد الطالبات<b>No. of Students</b></span><span class="sline"></span></div>'
            '<div class="scell"><span class="slbl">اسم المراقِبة<b>Invigilator</b></span><span class="sline"></span></div>'
            '<div class="scell"><span class="slbl">التوقيع<b>Signature</b></span><span class="sline"></span></div>'
            '</div>')

gchip=''
if GROUP:
    gchip=f'<span class="gchip">{e(GROUP.get("ar",""))}<b>{e(GROUP.get("en",""))}</b></span>'

GRADES=(MODE=='grades')
HCODE='كشف الدرجات' if GRADES else 'كشف التوقيع'
HEN=('Makeup Examination — Paper Exam Marks Record' if GRADES
     else 'Makeup Examination — Students’ Signature Record')
SUBAR=('كشف درجات الطالبات في الاختبار التعويضي الورقي (الكتابي) — نهاية الفصل الدراسي الأول' if GRADES
       else 'كشف توقيع الطالبات لأداء الاختبار التعويضي — نهاية الفصل الدراسي الأول')
SUBENG=('Students’ marks record for the paper (written) makeup exam — End of Term 1' if GRADES
        else 'Students’ signature record for the makeup exam — End of Term 1')
RFOOT=('كشف درجات الاختبار التعويضي — Makeup Exam Marks Record' if GRADES
       else 'كشف توقيع الاختبار التعويضي — Makeup Exam Signature Record')

def page(s):
    return (f'<section class="sheet"><div class="fcorner"></div>'
            f'<div class="fhead"><span class="fcode">{HCODE}</span> الاختبار التعويضي{gchip}'
            f'<span class="hen">{HEN}</span></div><div class="frule"></div>'
            f'<div class="formsub"><span class="ar">{SUBAR}</span>'
            f'<span class="en">{SUBENG}</span></div>'
            f'{sess_tbl(s)}'
            f'{hall_tbl(s)}'
            f'{note()}'
            f'{foot()}'
            f'<div class="rfoot">دليل تنظيم وإدارة الاختبارات المدرسية · العام الدراسي 2026/2027 · {RFOOT} '
            f'· School Exams Management Guide</div></section>')

pages="".join(page(s) for s in d['sheets'])

CSS="""
*{box-sizing:border-box;margin:0;padding:0}
:root{--green:#5E9A78;--green-d:#3E7A5E;--beige:#F5EFE8;--line:#D9D2C7;--ink:#33302B;--mut:#8A857C;--corner:url('__CORNER__')}
@page{size:A4 portrait;margin:9mm}
html,body{background:#fff;color:var(--ink);font-family:'Tajawal','Noto Kufi Arabic',sans-serif}
.sheet{padding:0;page-break-after:always}
.sheet:last-child{page-break-after:auto}
.fcorner{height:34px;background:var(--corner) top right/auto 34px no-repeat;margin:2px 0 14px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.fhead{font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:19px;text-align:right;line-height:1.25}
.fhead .hen{display:block;font-size:12px;font-weight:700;color:var(--mut);direction:ltr}
.fcode{color:var(--green);font-weight:900}
.gchip{display:inline-block;background:var(--green);color:#fff;font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:12.5px;padding:2px 12px;border-radius:999px;margin-right:10px;vertical-align:middle;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.gchip b{font-size:8.6px;font-weight:700;margin-right:6px;opacity:.9;direction:ltr}
.frule{height:2px;background:var(--green);margin:8px 0 5px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.formsub{color:var(--mut);font-size:11.5px;margin-bottom:8px;border-bottom:1px solid var(--line);padding-bottom:6px;line-height:1.4}
.formsub .en{display:block;font-size:10px;direction:ltr}
table.t{width:100%;border-collapse:collapse;font-size:12px;margin:0 0 6px;table-layout:fixed}
table.t.sess{margin:6px 0 10px}
table.t th,table.t td{border:1px solid var(--line);padding:6px 6px;text-align:center;vertical-align:middle}
table.t th{background:var(--beige);font-weight:700;-webkit-print-color-adjust:exact;print-color-adjust:exact}
table.t th .ar{display:block;font-size:11px}
table.t th .en{display:block;font-size:8.3px;font-weight:600;color:var(--green-d);direction:ltr;letter-spacing:.1px;margin-top:1px}
td .ar{display:block;font-size:11.5px}
td .en{display:block;font-size:8.6px;color:var(--mut);direction:ltr}
td.nm{font-weight:700;text-align:right;padding-right:9px}
td.nm .en{font-weight:600;text-align:left}
td.c-subj .ar{font-weight:700}
.htbl .c-no{width:28px}.htbl .c-grade{width:50px}.htbl .c-num{width:52px}
.htbl .c-day{width:92px}.htbl .c-subj{width:118px}.htbl .c-sig{width:96px}
.htbl .c-mark{width:86px}.htbl .c-csig{width:120px}
.htbl .c-day .en{font-weight:700;color:var(--green-d)}
table.htbl td.sig.mark{background:#F4F8F5;font-weight:800;font-size:13px;color:var(--green-d);-webkit-print-color-adjust:exact;print-color-adjust:exact}
table.htbl td.sig{height:28px}
table.htbl tr:nth-child(even) td{background:#FBFAF7;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.note{background:#F4F8F5;border:1px solid #D7E7DD;border-right:4px solid var(--green);border-radius:6px;padding:7px 11px;font-size:10px;line-height:1.55;margin:8px 0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.note .en{display:block;direction:ltr;color:var(--mut);font-size:9px;margin-top:3px;border-top:1px dashed #D7E7DD;padding-top:3px}
.sgrid{display:flex;gap:10px;margin:10px 0 2px}
.scell{flex:1;border:1px solid var(--line);border-radius:7px;padding:7px 10px;display:flex;flex-direction:column;gap:8px}
.slbl{font-family:'Cairo','Tajawal',sans-serif;font-weight:800;font-size:11px;color:var(--green-d)}
.slbl b{display:block;font-size:8.3px;font-weight:700;color:var(--mut);direction:ltr}
.sline{height:17px;border-bottom:1.5px dotted var(--line)}
.rfoot{text-align:center;font-size:8.3px;color:#B3AC9F;border-top:1.5px solid var(--green);padding-top:6px;margin-top:10px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
""".replace('__CORNER__',CORNER)
doc=f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="UTF-8"><style>{FONT}\n{CSS}</style></head><body>{pages}</body></html>'
open(OUT,'w',encoding='utf-8').write(doc)
print('ok |',OUT.split("/")[-1],'| sheets',len(d['sheets']),'| mode',MODE)
