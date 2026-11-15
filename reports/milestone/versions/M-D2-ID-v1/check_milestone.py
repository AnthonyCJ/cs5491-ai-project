"""Check D2 document bindings, saved-data correspondence and PDF structure.

This reads evidence only. It neither solves nor scores scientific cases.
Automated checks do not replace actual page inspection or user acceptance.
"""
import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

def no_subprocess(event,args):
    if event in ('subprocess.Popen','os.system','os.posix_spawn','os.spawn'):
        raise RuntimeError('Document checker does not launch subprocesses')
sys.addaudithook(no_subprocess)
import pdfplumber
from pypdf import PdfReader

DIRECTORY=Path(__file__).resolve().parent
ROOT=DIRECTORY.parents[3]
T2=ROOT/'results/T2-FORMAL-20261004-004'
T3=ROOT/'results/T3-ANALYSIS-20261005-001'

def read(path): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def compact(text):
    # Preserve mathematical character identity. NFKC would erase the difference
    # between subscripts/superscripts and ordinary digits or letters.
    return re.sub(r'\s+','',unicodedata.normalize('NFC',text))

def check(pdf,output):
    issues=[]; findings={}
    def need(condition,message):
        if not condition: issues.append(message)
    index=read(DIRECTORY/'sources.json'); info=read(pdf.parent/'build-info.json')
    need(sha(pdf)==info['pdf_sha256'],'PDF differs from build record')
    need(sha(DIRECTORY/'milestone.md')==info['source_sha256'],'Source differs from build record')
    need(sha(DIRECTORY/'build_milestone.py')==info['generator_sha256'],'Generator differs from build record')
    need(sha(DIRECTORY/'sources.json')==info['sources_sha256'],'Input index differs from build record')
    need(sha(pdf.parent/'resolved-source.md')==info['resolved_source_sha256'],'Resolved source differs')
    need(sha(pdf.parent/'comparison-data.json')==info['comparison_data_sha256'],'Comparison data differs')
    for name,expected in index['repository_inputs_sha256'].items(): need(sha(ROOT/name)==expected,'Frozen input differs: '+name)
    for name,expected in index['report_inputs_sha256'].items(): need(sha(DIRECTORY/name)==expected,'Report input differs: '+name)
    summary=read(T2/'summary.json'); formal={r['case_id']:r for r in summary['numerical_results']}
    plotted=read(pdf.parent/'comparison-data.json')['points']
    need(len(plotted)==30 and {r['case_id'] for r in plotted}==set(formal),'30-condition coverage')
    for row in plotted:
        original=formal[row['case_id']]
        need(Decimal(row['optimized_estimated_latency_ms'])*10000==original['objective_scaled'],'Exact objective: '+row['case_id'])
        need(row['objective_scaled']==original['objective_scaled']==original['best_bound_scaled'],'Bound: '+row['case_id'])
        need(Decimal(row['baseline_estimated_latency_ms'])==Decimal(original['baseline_estimated_latency_ms']),'Baseline: '+row['case_id'])
        need(original['state']=='passed' and original['solver_status']=='OPTIMAL' and original['relative_gap']==0,'State: '+row['case_id'])
    provenance=read(T3/'provenance.json'); anchors={r['case_id']:r for r in provenance['case_sources']}
    placement_checks=[]
    for case_id in ['mlp-L13','mlp-L14','attention-L05','attention-L06']:
        picture=read(T3/f'figures/placement-{case_id}.data.json')
        case=read(ROOT/anchors[case_id]['case']); graph=case['validated']; audit=graph['audit']
        need(picture['nodes']==graph['nodes'] and picture['edges']==graph['edges'],'Complete graph: '+case_id)
        need(picture['node_input_levels']==audit['l_in'] and picture['node_output_levels']==audit['l_out'],'Graph levels: '+case_id)
        need(picture['edge_levels']==audit['edge_levels'],'Edge levels: '+case_id)
        need({n['id'] for n in picture['drawn_nodes']}=={n[0] for n in graph['nodes']},'Drawn nodes: '+case_id)
        need(len(picture['drawn_edges'])==len(graph['edges']),'Drawn edges: '+case_id)
        for n in picture['drawn_nodes']:
            need(n['input_level']==audit['l_in'][n['id']] and n['output_level']==audit['l_out'][n['id']],'Node label: '+case_id+'/'+n['id'])
        for edge in picture['drawn_edges']:
            need(edge['label']==f"L={edge['level']}  ct={edge['ciphertexts']}",'Edge label: '+case_id)
        placement_checks.append({'case_id':case_id,'nodes':len(graph['nodes']),'edges':len(graph['edges'])})
    # These checks reconcile saved observations; they do not rerun an optimizer.
    costs={r['case_id']:r for r in read(T3/'case-explanations.json')['selected_cases']}
    def amount(case,group,key): return Decimal(costs[case][group][key])
    need(amount('mlp-L13','optimized_costs','total_ms')-amount('mlp-L14','optimized_costs','total_ms')==Decimal('4160.60')-Decimal('2.24'),'MLP cost transition')
    need(amount('attention-L05','optimized_costs','total_ms')-amount('attention-L06','optimized_costs','total_ms')==Decimal('4160.60'),'Attention cost transition')
    need(amount('attention-L05','baseline_costs','ordinary_ms')-amount('attention-L05','optimized_costs','ordinary_ms')==Decimal('8900.0554'),'Attention ordinary saving')
    need(amount('attention-L05','baseline_costs','total_ms')-amount('attention-L05','optimized_costs','total_ms')==Decimal('7859.9054'),'Attention net saving')
    reader=PdfReader(pdf); need(len(reader.pages)==4,'Expected exactly four pages')
    text='\n'.join(p.extract_text() or '' for p in reader.pages); normalized=compact(text)
    prose=(pdf.parent/'resolved-source.md').read_text(encoding='utf-8')
    paragraphs=[]
    for block in prose.strip().split('\n\n'):
        if block=='<!-- pagebreak -->' or block.startswith('[Figure 1:'): continue
        value=re.sub(r'^#{1,2} ','',block)
        value=re.sub(r'\[([^\]]+)\]\([^\s)]+\)',r'\1',value)
        if ' | ' in value and value.startswith('Graph | Input'):
            for line in value.splitlines():
                for cell in line.split(' | '): need(compact(cell) in normalized,'Table text missing: '+cell)
        else:
            need(compact(value) in normalized,'Source paragraph missing: '+value[:90]); paragraphs.append(value)
    identity=read(DIRECTORY/'identity.json')
    for member in identity['members']:
        need(member['confirmed_english_name'] in text and member['student_id'] in text,'Identity missing')
    need(identity['contact_email'] in text,'Contact missing')
    links=[]; pages=[]; margin=2.5/2.54*72
    with pdfplumber.open(pdf) as document:
        for number,page in enumerate(document.pages,1):
            need(abs(page.width-595.2756)<.1 and abs(page.height-841.8898)<.1,'A4 dimensions')
            chars=[c for c in page.chars if c['text'].strip()]
            fonts=sorted({c['fontname'] for c in chars})
            sizes=sorted({round(c['size'],3) for c in chars})
            need(all(abs(c['size']-12)<.05 for c in chars),'Non-12pt text on page '+str(number))
            need(all('TimesNewRoman' in c['fontname'] for c in chars),'Non-Times New Roman text')
            outside=[c for c in chars if c['x0']<margin-.8 or c['x1']>page.width-margin+.8 or c['top']<margin-.8 or c['bottom']>page.height-margin+.8]
            need(not outside,'Text beyond margins on page '+str(number))
            pages.append({'page':number,'width':page.width,'height':page.height,'fonts':fonts,'font_sizes':sizes,'characters':len(chars),'out_of_margin_characters':len(outside)})
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            annotation=ref.get_object(); action=annotation.get('/A',{})
            if action.get('/URI'): links.append(str(action['/URI']))
        for font_ref in page['/Resources'].get('/Font',{}).values():
            font=font_ref.get_object()
            if 'TimesNewRoman' in str(font.get('/BaseFont','')):
                descriptor=font.get('/FontDescriptor')
                need(descriptor is not None and any(k in descriptor.get_object() for k in ['/FontFile','/FontFile2','/FontFile3']),'Font not embedded')
    expected_links=re.findall(r'\]\((https://[^\s)]+)\)',prose)
    need(sorted(links)==sorted(expected_links),'PDF link targets differ from source')
    homepage='https://github.com/AnthonyCJ/cs5491-ai-project'
    need(text.count(homepage)==1,'Repository homepage must be visibly printed exactly once')
    need(links.count(homepage)==1,'Repository homepage must have one clickable target')
    need('Estimatedlatency(10³ms)' in normalized,'Mathematical chart axis label missing')
    math_characters=sorted({c for c in prose if c in 'ᵥᵤₖ₁₂₀⁵³⁻⁷⁹¹²×→≤≥−∑'})
    math_counts={c:{'source':prose.count(c),'pdf':text.count(c)} for c in math_characters}
    for c in math_characters: need(text.count(c)>=prose.count(c),'Mathematical character missing or changed: '+c)
    need('\ufffd' not in text and '\x00' not in text,'Missing-glyph replacement found')
    findings.update({'status':'passed' if not issues else 'findings','issues':issues,'pdf_sha256':sha(pdf),
        'checked_at_utc':datetime.now(timezone.utc).isoformat(),'pages':pages,'source_paragraphs_checked':len(paragraphs),
        'formal_conditions_checked':len(formal),'placements':placement_checks,'pdf_links':links,
        'repository_inputs_checked':len(index['repository_inputs_sha256']),'new_solver_or_scorer_calls':0,
        'document_revision':'R5-provenance-wording','mathematical_character_counts':math_counts,
        'formula_paragraphs_included_in_full_source_correspondence':True,'normalization':'NFC plus whitespace removal only; mathematical identity retained',
        'repository_homepage_visible_and_clickable_once':text.count(homepage)==1 and links.count(homepage)==1,
        'visual_inspection':'separate assistant page inspection required','T3_whole_package_human_acceptance':'not asserted','user_acceptance':'pending'})
    output.parent.mkdir(parents=True,exist_ok=True)
    if output.exists(): raise FileExistsError('Preserve prior check records')
    output.write_text(json.dumps(findings,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(findings,ensure_ascii=False,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--pdf',type=Path,required=True); p.add_argument('--output',type=Path,required=True)
    a=p.parse_args(); check(a.pdf.resolve(),a.output.resolve())
