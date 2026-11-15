"""Build the D2 report from pinned saved evidence; never run an optimizer.

Requires ReportLab 4.4.9 and licensed Times New Roman fonts. Outputs must be
fresh. Existing reports, scientific records and shared helpers are untouched.
"""
import argparse
from datetime import datetime, timezone
from decimal import Decimal
from functools import partial
import hashlib
import json
from pathlib import Path
import platform
import re
import sys
from xml.sax.saxutils import escape

def no_subprocess(event, args):
    if event in ('subprocess.Popen', 'os.system', 'os.posix_spawn', 'os.spawn'):
        raise RuntimeError('This document worker does not launch subprocesses')
sys.addaudithook(no_subprocess)

import reportlab
from reportlab.graphics.shapes import Drawing, Line, String, Circle, PolyLine
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Table, TableStyle

DIRECTORY = Path(__file__).resolve().parent
ROOT = DIRECTORY.parents[3]
VERSION = 'M-D2-ID-v1'
T2 = ROOT / 'results/T2-FORMAL-20261004-004'
T3 = ROOT / 'results/T3-ANALYSIS-20261005-001'

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def checked_data():
    index = read_json(DIRECTORY/'sources.json')
    if index['artifact_version'] != VERSION: raise ValueError('Version mismatch')
    for name, expected in index['repository_inputs_sha256'].items():
        if digest(ROOT/name) != expected: raise ValueError('Pinned input changed: '+name)
    for name, expected in index['report_inputs_sha256'].items():
        if digest(DIRECTORY/name) != expected: raise ValueError('Report input changed: '+name)
    summary = read_json(T2/'summary.json')
    points = []
    for module in ['mlp', 'attention']:
        points.extend(read_json(T3/f'figures/comparison-{module}.data.json')['points'])
    formal = {r['case_id']:r for r in summary['numerical_results']}
    if len(points) != 30 or len(formal) != 30: raise ValueError('Expected all 30 conditions')
    for row in points:
        original = formal[row['case_id']]
        pairs = [('optimized_estimated_latency_ms','estimated_latency_ms'),
                 ('baseline_estimated_latency_ms','baseline_estimated_latency_ms'),
                 ('objective_scaled','objective_scaled'),('best_bound_scaled','best_bound_scaled'),
                 ('solver_status','solver_status'),('relative_gap','relative_gap')]
        for left,right in pairs:
            if row[left] != original[right]: raise ValueError(f'T3/T2 disagreement: {row["case_id"]}/{left}')
        if row['saved_check_status'] != 'passed' or row['solver_status'] != 'OPTIMAL': raise ValueError('Saved status')
        if row['objective_scaled'] != row['best_bound_scaled'] or row['relative_gap'] != 0: raise ValueError('Saved bound')
        if Decimal(row['optimized_estimated_latency_ms']) >= Decimal(row['baseline_estimated_latency_ms']): raise ValueError('No strict improvement')
    return index, summary, points

def table_rows(points):
    rows = [['Graph','Input','Baseline (ms)','Optimized (ms)','Reduction (%)']]
    groups = [('mlp',0,13),('mlp',14,14),('attention',0,5),('attention',6,14)]
    for module,lo,hi in groups:
        selected=[r for r in points if r['module']==module and lo<=r['l_init']<=hi]
        baselines=[Decimal(r['baseline_estimated_latency_ms']) for r in selected]
        reductions=[Decimal(r['reduction_percent']) for r in selected]
        opt={r['optimized_estimated_latency_ms'] for r in selected}
        if len(opt)!=1: raise ValueError('Plateau grouping changed')
        br=f'{min(baselines):.4f}' if min(baselines)==max(baselines) else f'{min(baselines):.4f}-{max(baselines):.4f}'
        rr=f'{min(reductions):.4f}' if min(reductions)==max(reductions) else f'{min(reductions):.4f}-{max(reductions):.4f}'
        rows.append(['MLP' if module=='mlp' else 'Attention',str(lo) if lo==hi else f'{lo}-{hi}',br,next(iter(opt)),rr])
    return rows

def chart(points, width):
    d=Drawing(width,196)
    ink=colors.HexColor('#203b54'); blue=colors.HexColor('#126a95'); gray=colors.HexColor('#555555')
    def text(x,y,value,anchor='start',color=ink,font='D2TNR'):
        d.add(String(x,y,str(value),fontName=font,fontSize=12,textAnchor=anchor,fillColor=color))
    text(0,183,'Estimated latency (10³ ms)')
    for x,label,col in [(235,'Baseline',gray),(335,'Optimized',blue)]:
        d.add(Line(x,187,x+18,187,strokeColor=col,strokeWidth=1.4)); text(x+23,183,label)
    for panel,(module,low,high,ticks) in enumerate([('mlp',20,30,[20,25,30]),('attention',40,56,[40,48,56])]):
        left=33+panel*(width/2+4); bottom=42; w=width/2-45; h=96
        text(left+w/2,155,'MLP' if module=='mlp' else 'Attention',anchor='middle',font='D2TNRBold')
        for value in ticks:
            y=bottom+(value-low)/(high-low)*h
            d.add(Line(left,y,left+w,y,strokeColor=colors.HexColor('#d8e0e5'),strokeWidth=.4)); text(left-5,y-4,value,anchor='end')
        for value in [0,5,10,14]:
            x=left+value/14*w
            d.add(Line(x,bottom,x,bottom-3,strokeColor=ink,strokeWidth=.5)); text(x,bottom-17,value,anchor='middle')
        text(left+w/2,6,'Input level',anchor='middle')
        d.add(Line(left,bottom,left+w,bottom,strokeColor=ink,strokeWidth=.6))
        chosen=sorted((r for r in points if r['module']==module),key=lambda r:r['l_init'])
        for field,col in [('baseline_estimated_latency_ms',gray),('optimized_estimated_latency_ms',blue)]:
            coords=[]
            for r in chosen:
                x=left+r['l_init']/14*w; y=bottom+(float(r[field])/1000-low)/(high-low)*h
                coords.extend([x,y])
            d.add(PolyLine(coords,strokeColor=col,strokeWidth=1.3,fillColor=None))
            for x,y in zip(coords[::2],coords[1::2]): d.add(Circle(x,y,1.8,fillColor=col,strokeColor=col))
    return d

def inline(value):
    parts=[]; last=0
    for match in re.finditer(r'\[([^\]]+)\]\((https://[^\s)]+)\)',value):
        parts.append(escape(value[last:match.start()]))
        parts.append('<link href="'+escape(match.group(2),{'"':'&quot;'})+'" color="#14547b">'+escape(match.group(1))+'</link>')
        last=match.end()
    parts.append(escape(value[last:]))
    return ''.join(parts).replace('\n','<br/>')

def build(output,font_dir):
    index,summary,points=checked_data()
    output=output.resolve()
    if output != DIRECTORY/'milestone.pdf':
        allowed=False
        try:
            rel=output.relative_to(ROOT/'results')
            allowed=len(rel.parts)==2 and rel.parts[0].startswith('local-') and rel.name=='milestone.pdf'
        except ValueError: pass
        try:
            rel=output.relative_to(ROOT.parent/'tmp/d2')
            allowed=allowed or (len(rel.parts)==2 and rel.name=='milestone.pdf')
        except ValueError: pass
        if not allowed: raise ValueError('Choose the version output or a fresh results/local-*/milestone.pdf')
    filenames=['milestone.pdf','build-info.json','resolved-source.md','comparison-data.json']
    if any((output.parent/n).exists() for n in filenames): raise FileExistsError('Preserve existing outputs; choose a fresh directory')
    for name,filename in [('D2TNR','times.ttf'),('D2TNRBold','timesbd.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(font_dir/filename)))
    body=ParagraphStyle('Body',fontName='D2TNR',fontSize=12,leading=12,spaceAfter=6,allowWidows=0,allowOrphans=0)
    heading=ParagraphStyle('Heading',parent=body,fontName='D2TNRBold',spaceBefore=3,spaceAfter=6,keepWithNext=True)
    title=ParagraphStyle('Title',parent=heading,spaceBefore=0)
    cell=ParagraphStyle('Cell',parent=body,spaceAfter=0)
    headcell=ParagraphStyle('HeadCell',parent=cell,fontName='D2TNRBold')
    resource=summary['resources']
    values={'SOLVE_SUM':f"{resource['solver_wall_seconds_sum']:.4f}",
            'CORE_RSS':f"{resource['max_core_sampled_rss_bytes']/1048576:.3f}",
            'ATTEMPT_WALL':f"{resource['attempt_wall_seconds_sum']:.4f}",
            'CPU_SUM':f"{resource['all_process_cpu_seconds_sum']:.4f}"}
    prose=(DIRECTORY/'milestone.md').read_text(encoding='utf-8')
    # Mathematical Unicode uses glyphs in the same full-size Times New Roman
    # font. No smaller font runs, baseline offsets or reduced format limits.
    for font_name in ['D2TNR','D2TNRBold']:
        glyphs=pdfmetrics.getFont(font_name).face.charToGlyph
        missing=sorted({c for c in prose+'Estimated latency (10³ ms)' if not c.isspace() and ord(c) not in glyphs})
        if missing: raise ValueError('Missing '+font_name+' glyphs: '+repr(missing))
    for key,value in values.items(): prose=prose.replace('{{'+key+'}}',value)
    if set(re.findall(r'\{\{([^}]+)\}\}',prose))!={'RESULTS_TABLE','LATENCY_FIGURE'}: raise ValueError('Unresolved field')
    rows=table_rows(points)
    resolved=prose.replace('{{RESULTS_TABLE}}','\n'.join(' | '.join(r) for r in rows)).replace('{{LATENCY_FIGURE}}','[Figure 1: all 30 T3 points, numerically checked against T2; vector drawing in PDF.]')
    margin=2.5*cm; width=A4[0]-2*margin; story=[]
    for block in prose.strip().split('\n\n'):
        if block=='<!-- pagebreak -->': story.append(PageBreak())
        elif block=='{{LATENCY_FIGURE}}': story.append(chart(points,width))
        elif block=='{{RESULTS_TABLE}}':
            data=[[Paragraph(escape(v),headcell if i==0 else cell) for v in row] for i,row in enumerate(rows)]
            table=Table(data,colWidths=[65,42,139,105,width-351],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf1f4')),('LINEBELOW',(0,0),(-1,0),.7,colors.black),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#bcc8d0')),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            table.spaceAfter=6; story.append(table)
        else:
            style=heading if block.startswith('## ') else title if block.startswith('# ') else body
            value=block[3:] if block.startswith('## ') else block[2:] if block.startswith('# ') else block
            story.append(Paragraph(inline(value),style))
    output.parent.mkdir(parents=True,exist_ok=True)
    identity=read_json(DIRECTORY/'identity.json')
    doc=BaseDocTemplate(str(output),pagesize=A4,leftMargin=margin,rightMargin=margin,topMargin=margin,bottomMargin=margin+20,
        title='Automated Bootstrapping Placement for Encrypted Inference',author='; '.join(m['confirmed_english_name'] for m in identity['members']),subject='CS5491 Milestone '+VERSION)
    frame=Frame(margin,margin+20,width,A4[1]-2*margin-20,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    def footer(canvas,document):
        canvas.setFont('D2TNR',12); canvas.drawCentredString(A4[0]/2,margin+3,str(document.page))
    doc.addPageTemplates(PageTemplate(id='D2',frames=[frame],onPage=footer))
    doc.build(story,canvasmaker=partial(Canvas,invariant=1))
    (output.parent/'resolved-source.md').write_text(resolved,encoding='utf-8',newline='\n')
    write_json(output.parent/'comparison-data.json',{'source':'T3-ANALYSIS-20261005-001','formal_source':'T2-FORMAL-20261004-004','points':points,'table':rows})
    write_json(output.parent/'build-info.json',{'artifact_version':VERSION,'document_revision':'R5-provenance-wording','created_at_utc':datetime.now(timezone.utc).isoformat(),
        'source_sha256':digest(DIRECTORY/'milestone.md'),'generator_sha256':digest(__file__),'sources_sha256':digest(DIRECTORY/'sources.json'),
        'pdf_sha256':digest(output),'resolved_source_sha256':digest(output.parent/'resolved-source.md'),
        'comparison_data_sha256':digest(output.parent/'comparison-data.json'),'identity_sha256':digest(DIRECTORY/'identity.json'),
        'page_count':doc.page,'format':{'paper':'A4','font':'Times New Roman','font_pt':12,'leading_pt':12,'margins_cm':[2.5]*4},
        'fonts_sha256':{name:digest(font_dir/name) for name in ['times.ttf','timesbd.ttf']},
        'runtime':{'python':platform.python_version(),'reportlab':reportlab.Version},'resolved_values':values,
        'repository_inputs_checked':len(index['repository_inputs_sha256']),'new_solver_or_scorer_calls':0,
        'mathematical_typography':'Unicode subscripts, superscripts and mathematical signs in embedded Times New Roman at 12 pt; no smaller font runs',
        'human_acceptance':'pending','publication':'local only, awaiting later unified publication','milestone_grading_release_designated':False})
    print(json.dumps({'version':VERSION,'pages':doc.page,'pdf':str(output),'pdf_sha256':digest(output),'new_solver_or_scorer_calls':0},indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--font-dir',type=Path,default=Path('C:/Windows/Fonts'))
    args=parser.parse_args(); build(args.output,args.font_dir)
