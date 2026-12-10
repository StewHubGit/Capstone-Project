"""Document actual inference without altering its first-run file or human sign-off."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    path=ROOT/'ai/runs/20261210T043934796576Z.json'
    raw=path.read_bytes();run=json.loads(raw)
    sources=json.loads(run['prompt'].split('\n\nSOURCES:\n',1)[1])
    output=json.loads(run['raw_output'])
    audit={'first_run_file':str(path.relative_to(ROOT)), 'first_run_sha256':hashlib.sha256(raw).hexdigest(),
           'actor':'OpenAI Codex verification; independent human disposition still pending',
           'model':run['exposed_model'],'version':'not exposed','guard_status':run['status'],
           'citation_checks':[{'finding':n,'source_id':f['source_id'],'quote':f['quote'],
               'exact_contiguous_match':f['quote'] in sources[f['source_id']]['text']}
               for n,f in enumerate(output['findings'],1)],
           'disposition':'Reject first response for decision use; preserve it; challenge and independently review correction'}
    (ROOT/'validation/purdue_first_run_audit.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    files=[ROOT/'README.md']+list((ROOT/'docs').glob('*.md'))+list((ROOT/'videos').glob('*.md'))
    for p in files:
        text=p.read_text(encoding='utf-8')
        text=text.replace('Purdue GenAI Studio is the configured in-system qualitative reviewer; its completed run and human disposition are pending.',
          'Purdue GenAI Studio performed an in-system qualitative review; its first response was rejected by the citation guard. A corrected response and independent human disposition remain pending.')
        text=text.replace('Purdue GenAI Studio is the configured in-system qualitative reviewer; its completed run and human disposition remain pending.',
          'Purdue GenAI Studio performed an in-system qualitative review; its first response was rejected by the citation guard. A corrected response and independent human disposition remain pending.')
        text=text.replace('Actual Purdue inference and independent disposition remain pending in this draft.',
          'The first actual Purdue response was rejected for unsupported quotations; its correction and independent disposition remain pending.')
        p.write_text(text,encoding='utf-8')
    p=ROOT/'docs/validation-and-ai-use.md';text=p.read_text(encoding='utf-8')
    text += '''\n## Actual Purdue inference, guard rejection and challenge\n\nThe actual gpt-oss:120b response was received December 9 at 11:39 p.m. Eastern; the serving version/build was not exposed. [First-run review](../validation/PURDUE_FIRST_RUN_REVIEW.md) and [source-snapshot quotation audit](../validation/purdue_first_run_audit.json) preserve the rejected response. All three quote fields fail exact contiguous matching. Codex also challenged security-type, reserve-context and evidence-versus-breach interpretations. The prompt was corrected to remove its own ETF-only framing and supply executed portfolio context. [Follow-up challenge](../ai/CHALLENGE_FIRST_RUN.txt). No guard was relaxed, no first response overwritten and no human sign-off manufactured. Corrected response and Sam’s independent disposition remain pending.\n'''
    p.write_text(text,encoding='utf-8')
    print('Actual first-run audit saved; original SHA256:',audit['first_run_sha256'])

if __name__=='__main__':main()
