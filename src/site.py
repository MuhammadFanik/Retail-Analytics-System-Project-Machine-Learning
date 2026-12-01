import json
from .db import ROOT

def export(data):
    template=(ROOT/'dashboard_template.html').read_text()
    (ROOT/'docs/index.html').write_text(template.replace('/*DATA*/null',json.dumps(data,default=str).replace('<','\\u003c')),encoding='utf-8')
