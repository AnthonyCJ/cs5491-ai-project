"""Render an existing report for visual inspection; create a fresh directory."""
import argparse
from datetime import datetime,timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import sys
import time

# The installed PDF library calls platform.system() during import. On this
# Windows interpreter that can synchronously run cmd.exe /c ver. Populate the
# real stdlib cache in THIS worker before denying further subprocess creation.
# The outer D2 runner bounds and records this entire initialization as well.
initializing = True
initialization_started = time.monotonic()
query_events = []
system_command = (Path(os.environ.get('SystemRoot','C:/Windows'))/'System32/cmd.exe').resolve()
def guard_subprocess(event,args):
    if event not in ('subprocess.Popen','os.system','os.posix_spawn','os.spawn'):
        return
    allowed = False
    if initializing and event == 'subprocess.Popen' and sys.platform == 'win32':
        executable, command, cwd, env = args
        permitted = [f'{executable} /c "{value}"' for value in ('ver','command /c ver','cmd /c ver')]
        allowed = (os.path.normcase(str(Path(executable).resolve())) == os.path.normcase(str(system_command))
                   and isinstance(command,str) and command in permitted)
        query_events.append({'event':event,'executable':str(executable),'command':str(command),'allowed':allowed})
    if not allowed:
        raise RuntimeError('Renderer permits only the real Windows version query during initialization; subprocesses are otherwise forbidden')
sys.addaudithook(guard_subprocess)
system_name = platform.system()
real_uname = platform.uname()
cached_uname = platform.uname()
if real_uname is not cached_uname:
    raise RuntimeError('Real platform query was not cached')
initializing = False
initialization = {
    'pid':os.getpid(),'system':system_name,
    'uname':{name:getattr(real_uname,name) for name in ('system','node','release','version','machine')},
    'stdlib_cache_reused':True,'system_queries':query_events,
    'system_command_sha256':hashlib.sha256(system_command.read_bytes()).hexdigest() if query_events else None,
    'query_completion':'platform.system/uname returned; any stdlib check_output query waited for its child',
    'subprocesses_forbidden_before_pdf_library_import':True,
    'elapsed_seconds':time.monotonic()-initialization_started,
}
print(json.dumps({'initialization':initialization}),flush=True)
import pypdfium2 as pdfium
if platform.uname() is not real_uname or platform.system() != system_name:
    raise RuntimeError('PDF import did not preserve the initialized system cache')

def render(pdf,output):
    if output.exists(): raise FileExistsError('Choose a fresh render directory')
    output.mkdir(parents=True)
    rows=[]; document=pdfium.PdfDocument(str(pdf))
    for i in range(len(document)):
        page=document[i]; bitmap=page.render(scale=150/72); image=bitmap.to_pil()
        name=f'page-{i+1}.png'; image.save(output/name)
        rows.append({'page':i+1,'file':name,'width':image.width,'height':image.height,'sha256':hashlib.sha256((output/name).read_bytes()).hexdigest()})
        image.close(); bitmap.close(); page.close()
    document.close()
    record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
        'dpi':150,'renderer':'pypdfium2','version':importlib.metadata.version('pypdfium2'),'pages':rows,
        'initialization':initialization,'actual_visual_inspection':'not implied by rendering'}
    (output/'render-info.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(record,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--pdf',type=Path,required=True); p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args(); render(a.pdf.resolve(),a.output_dir.resolve())
