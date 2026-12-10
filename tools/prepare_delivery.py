"""Generate checklist-aligned fourteen-row manifest and matching frozen attachments."""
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
    rows={
      1:('Research evolution — not required',location('docs/development-checkpoints.md'),'Editions A/B are not submitted under the November 10 owner ruling; optional retrospective checkpoints are linked.'),
      2:('Repository',location(),'README, app.py, requirements.txt, .env.example, source and evidence; public repository access and final update tracked below.'),
      3:('Visible executed output',location('results/RESULTS.md'),'Material inputs, as-of dates and decision; JSON and HTML copies alongside.'),
      8:('Decision memo',location('docs/decision-memo.md'),'Sam adopted defer Intel / $0 live / revise system; historical valuation boundary disclosed.'),
      11:('Validation and AI use',location('docs/validation-and-ai-use.md'),'Includes sources, tests, AI dispositions and linked Locked Changed-Input Record. Reconciliation assistance and transcript qualifications are disclosed.'),
      12:('Optional deployed output',location('results/RESULTS.html'),'No live deployment claimed; this GitHub HTML artifact is the offline visible-output alternative. Deployment is optional.'),
      13:('Launch-post draft',location('docs/launch-post.md'),'Approximately 800 words; publication optional.'),
      14:('Named AI-component pointer',location('ai_review.py'),'run_purdue_review; build_review_prompt; validate_review; reviewed_status. Evidence: ai/SAM_FINAL_DISPOSITION.md and captured ai/runs/.'),
    }
    lines=['# Capstone submission manifest', '',
      'Fourteen-row mapping follows the shared seven-part submission architecture, its separate video/transcript rows and optional deployment row, and the two capstone extensions. The official checklist and capstone brief were checked December 10, 2026; any assignment-specific Brightspace fields control.', '',
      'Deadline: December 10, 2026 at 11:59 p.m. Eastern Time. Local assembly does not establish submission.', '',
      '| Row | Evidence | Location | Status / notes |','| --- | --- | --- | --- |']
    for video in d['videos']:
        n=video['number'];url=video.get('youtube_url')
        if url and not re.fullmatch(r'https://(?:www\.)?(?:youtube\.com/watch\?v=[A-Za-z0-9_-]+|youtu\.be/[A-Za-z0-9_-]+)',url):
            raise ValueError(f'Video {n} needs a plain YouTube video URL')
        maximum={1:360,2:600,3:480}[n]
        duration=video.get('duration_seconds')
        duration_text='not measured' if duration is None else f'{duration//60}:{duration%60:02d}'
        if duration is not None and video.get('duration_basis'):
            duration_text += ' (Studio verified)' if video.get('duration_verified_in_studio') else ' (local recording metadata)' if video.get('local_media_duration_verified') else ' (reported by Sam)'
        if duration is not None and (type(duration) is not int or not 0<duration<=maximum):
            raise ValueError(f'Video {n} duration exceeds cap or is invalid')
        loc=f'[YouTube Video {n}]({url})' if url else 'UNRESOLVED — actual YouTube link required'
        video_row={1:4,2:6,3:9}[n]
        transcript_row={1:5,2:7,3:10}[n]
        rows[video_row]=(f'Video {n}',loc,f"YouTube; {video.get('title',f'Capstone Video {n}')}; duration {duration_text}; cap {maximum//60}:00. Final face/access/caption checks tracked below.")
        rows[transcript_row]=(f'Video {n} transcript',location(video['transcript_path']),'Actual caption-derived plain text with lexical corrections and explicit financial/timing qualifications; original sources preserved. Not a claim of complete audio verification.')
    assert set(rows)==set(range(1,15))
    for number,(title,loc,note) in sorted(rows.items()):
        lines.append(f'| {number} | {title} | {loc} | {note} |')
    lines += ['', '## Transcripts and timestamp indices', '',
      'Actual transcripts must match actual recordings, be corrected and enabled on YouTube. Draft scripts are not transcripts. Do not substitute old Project 2 recordings.', '',
      '| Video | Actual transcript on GitHub | Timestamp index |','| --- | --- | --- |']
    for video in d['videos']:
        index=video.get('timestamp_index','PENDING final caption alignment and recording review')
        lines.append(f"| {video['number']} | {location(video['transcript_path'])} | {index} |")
    lines += ['', '## Access and freeze checks', '',
      f"- Repository instructional-team access verified: {d.get('github_access_verified',False)}.",
      f"- Public repository file access verified: {d.get('public_repository_access_verified',False)}; this does not establish named instructional-team access.",
      f"- Ownership/decision personally confirmed: {d.get('ownership_confirmed',False)}.",
      '- Human review: '+d.get('human_review_status','pending unless separately recorded; automated cold-run evidence is labeled')+'.',
      '- Check every material number/as-of date across output, memo, validation and actual transcripts.',
      '- Verify all videos logged out, Unlisted/Public, face on camera, within duration and with corrected transcripts enabled.',
      '- Verify opening AI/ownership/advice statements in README, memo, every video and launch draft.',
      '- Actual AI output/challenge/disposition: '+('completed with qualifications; BLOCK retained' if d.get('ai_review_completed') else 'pending')+'. Changed-input record: '+d.get('locked_validation_status','pending')+'.',
      '- Attach matching Markdown documents to Brightspace; do not upload video files.',
      f"- First successful Brightspace receipt saved: {d.get('brightspace_receipt_saved',False)}. Do not overwrite the first receipt.",
      '- Editions A/B and Research-Evolution.pdf are not required submissions under the supplied capstone-specific instructions.',
      '- Publication verification is recorded separately; generating this file establishes no video completion or Brightspace receipt.',
    ]
    (ROOT/'SUBMISSION_MANIFEST.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    dest=ROOT.parent/'Capstone_Brightspace_Attachments'
    dest.mkdir(exist_ok=True)
    matches=[]
    for source in ['docs/decision-memo.md','docs/validation-and-ai-use.md','docs/launch-post.md','SUBMISSION_MANIFEST.md']+[v['transcript_path'] for v in d['videos']]:
        origin=ROOT/source;target=dest/origin.name
        shutil.copy2(origin,target)
        matches.append({'source':source,'attachment':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'identical':origin.read_bytes()==target.read_bytes()})
    (dest/'ATTACHMENT_CHECKS.json').write_text(json.dumps(matches,indent=2)+'\n')
    (dest/'READ_BEFORE_SUBMITTING.txt').write_text('REVIEW PACKAGE, NOT A COMPLETED SUBMISSION. Read Projects/Capstone/START_HERE.md for current status; MORNING_HANDOFF.txt is historical. Mihir review is recorded with qualifications. All three video links and actual caption sources are received; final caption corrections/alignment, publication/access checks and Brightspace submission remain open. The changed-input record discloses AI assistance during result presentation; do not describe the whole reconciliation as AI-off. Regenerate matching attachments after final changes.\n',encoding='utf-8')
    print(dest)

if __name__ == '__main__':
    main()
