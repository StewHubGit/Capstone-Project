"""Generate a provisional fourteen-row manifest and byte-identical attachments."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT

def main():
    d=json.loads((ROOT/'delivery.json').read_text(encoding='utf-8'))
    repo=d.get('repository_url')
    if repo and not re.fullmatch(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo):
        raise ValueError('Use a GitHub repository root URL without a trailing slash')
    ref=d.get('ref','main')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+',ref):
        raise ValueError('Use a simple branch name or immutable SHA')
    def location(path=None):
        if not repo:
            return 'UNRESOLVED — repository not published/identified'
        return f'[{path or "Repository"}]({repo+("/blob/"+ref+"/"+path if path else "")})'
    specs=[
      ('1','Repository',None,'Team access must be confirmed'),
      ('2','README / startup','README.md','Root README controls the cold run'),
      ('3','Dependency / environment','requirements.txt','Python standard library; .env.example also included'),
      ('4','Runnable integrated source','app.py','Core numerical interface: engine.py::evaluate'),
      ('5','Visible executed output','results/RESULTS.md','Material inputs, dates and action; JSON and HTML alongside'),
      ('6','Decision memo','docs/decision-memo.md','Decision adopted by Sam; source-checked valuation-first revision'),
      ('7','Validation and AI use','docs/validation-and-ai-use.md','Actual Purdue review challenged; Sam completed qualified disposition and retained BLOCK' if d.get('ai_review_completed') else 'Actual AI inference and human disposition pending'),
      ('8','Locked Changed-Input Record','validation/LOCKED_CHANGED_INPUT_RECORD.md','Genuine fresh AI-off pre-run GitHub chronology pending'),
      ('9','Cross-component test','validation/cross_component_results.json','Executed AI-assisted diagnostic; not AI-off evidence'),
      ('10','Named AI component','ai_review.py','run_purdue_review; build_review_prompt; validate_review; reviewed_status'),
      ('11','Launch-post draft','docs/launch-post.md','Approximately 800 words; publication optional'),
    ]
    lines=['# Capstone submission manifest — provisional', '',
      '**Fourteen rows derived from the supplied requirements, not a claim to reproduce an unseen official template.** The Week 16 page explicitly calls for fourteen resolving rows. Confirm against any subsequently located student checklist.', '',
      'Deadline: December 10, 2026 at 11:59 p.m. Eastern Time. Local assembly does not establish submission.', '',
      '| Row | Evidence | Location | Status / notes |','| --- | --- | --- | --- |']
    for number,title,path,note in specs:
        lines.append(f'| {number} | {title} | {location(path)} | {note} |')
    for video in d['videos']:
        n=video['number'];url=video.get('youtube_url')
        if url and not re.fullmatch(r'https://(?:www\.)?(?:youtube\.com/watch\?v=[A-Za-z0-9_-]+|youtu\.be/[A-Za-z0-9_-]+)',url):
            raise ValueError(f'Video {n} needs a plain YouTube video URL')
        maximum={1:360,2:600,3:480}[n]
        duration=video.get('duration_seconds')
        duration_text='not measured' if duration is None else f'{duration//60}:{duration%60:02d}'
        if duration is not None and (type(duration) is not int or not 0<duration<=maximum):
            raise ValueError(f'Video {n} duration exceeds cap or is invalid')
        loc=f'[YouTube Video {n}]({url})' if url else 'UNRESOLVED — actual YouTube link required'
        lines.append(f'| {11+n} | Video {n} | {loc} | Duration {duration_text}; cap {maximum//60}:00; face/access/transcripts must be verified |')
    lines += ['', '## Transcripts and timestamp indices', '',
      'Actual transcripts must match actual recordings, be corrected and enabled on YouTube. Draft scripts are not transcripts. Do not substitute old Project 2 recordings.', '',
      '| Video | Actual transcript on GitHub | Timestamp index |','| --- | --- | --- |']
    for video in d['videos']:
        lines.append(f"| {video['number']} | {location(video['transcript_path'])} | PENDING actual edit: opening; material evidence/demo; conclusion |")
    lines += ['', '## Access and freeze checks', '',
      f"- Repository instructional-team access verified: {d.get('github_access_verified',False)}.",
      f"- Ownership/decision personally confirmed: {d.get('ownership_confirmed',False)}.",
      '- README-only human cold run: pending unless separately recorded; automated cold-run evidence is labeled.',
      '- Check every material number/as-of date across output, memo, validation and actual transcripts.',
      '- Verify all videos logged out, Unlisted/Public, face on camera, within duration and with corrected transcripts enabled.',
      '- Verify opening AI/ownership/advice statements in README, memo, every video and launch draft.',
      '- Actual AI output/challenge/disposition: '+('completed with qualifications; BLOCK retained' if d.get('ai_review_completed') else 'pending')+'. Immutable human pre-run GitHub prediction remains separately pending.',
      '- Attach matching Markdown documents to Brightspace; do not upload video files.',
      f"- First successful Brightspace receipt saved: {d.get('brightspace_receipt_saved',False)}. Do not overwrite the first receipt.",
      '- Editions A/B and Research-Evolution.pdf are not required submissions under the supplied capstone-specific instructions.',
      '- No repository publication, video completion or Brightspace receipt is asserted by generating this file.',
    ]
    (ROOT/'SUBMISSION_MANIFEST.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    dest=ROOT.parent/'Capstone_Brightspace_Attachments'
    dest.mkdir(exist_ok=True)
    matches=[]
    for source in ['docs/decision-memo.md','docs/validation-and-ai-use.md','docs/launch-post.md','SUBMISSION_MANIFEST.md']:
        origin=ROOT/source;target=dest/origin.name
        shutil.copy2(origin,target)
        matches.append({'source':source,'attachment':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'identical':origin.read_bytes()==target.read_bytes()})
    (dest/'ATTACHMENT_CHECKS.json').write_text(json.dumps(matches,indent=2)+'\n')
    (dest/'READ_BEFORE_SUBMITTING.txt').write_text('REVIEW DRAFTS, NOT A COMPLETED SUBMISSION. Complete human, AI, recording and publication evidence; regenerate these matching attachments afterward. Read Projects/Capstone/START_HERE.md. The manifest currently has unresolved links.\n')
    print(dest)

if __name__ == '__main__':
    main()
