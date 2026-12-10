"""Interactive, hidden-key Purdue connection. Never saves or prints the key."""
import getpass
import argparse
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ai_review import run_purdue_review

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--challenge-run',help='Saved first-run filename; challenge its actual response')
    args = parser.parse_args()
    print('Purdue evidence-review connection')
    print('Use a separate terminal. Leave the running app terminals open.')
    print('Paste your key at the hidden prompt and press Enter. It will not appear.')
    key = getpass.getpass('Purdue API key (hidden): ').strip()
    if not key:
        print('No key entered; nothing sent.')
        return 1
    os.environ['GENAI_API_KEY'] = key
    try:
        request = urllib.request.Request('https://genai.rcac.purdue.edu/api/models',
                  headers={'Authorization': 'Bearer '+key})
        model_ids = []
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.loads(response.read(2000000))
            entries = payload.get('data', payload.get('models', [])) if isinstance(payload, dict) else payload
            model_ids = sorted({entry['id'] for entry in entries
                         if isinstance(entry, dict) and isinstance(entry.get('id'), str)})
        except urllib.error.HTTPError as error:
            print(f'Model-list request returned HTTP {error.code}; no private response body displayed.')
            if error.code in (401, 403):
                print('Authentication/access was rejected. Choosing a model will not fix this.')
                print('Return to Purdue GenAI Studio > Settings > Account > API Keys.')
                print('Copy the complete API key (not its name), without quotes or a Bearer prefix.')
                print('Run this helper again with that key. If a fresh key is also rejected, contact RCAC with the error and time, never the key.')
                return 1
        except (urllib.error.URLError, TimeoutError, ValueError, TypeError):
            print('Could not read the model list. You can use an exact model ID shown in your Purdue account.')
        if model_ids:
            print('\nModels available to your account:')
            for number, model in enumerate(model_ids, 1):
                print(f'  {number}. {model}')
            recommended = next((m for m in model_ids if m == 'gpt-oss:120b'), None)
            if recommended:
                print(f'For this text review, choose {recommended} if you are unsure.')
            choice = input('Enter the model number: ').strip()
            if not choice.isdigit() or not 1 <= int(choice) <= len(model_ids):
                print('Invalid number; no inference sent. Run this helper again.')
                return 1
            model = model_ids[int(choice)-1]
        else:
            model = input('Enter the exact text-model ID from your Purdue account: ').strip()
            if not model:
                print('No model selected; no inference sent.')
                return 1
        os.environ['GENAI_MODEL'] = model
        print('\nSending the bundled evidence-review prompt. This may take up to 45 seconds...')
        path, record = run_purdue_review(challenge_run=args.challenge_run)
        print('\nResult:', record['status'])
        print('Evidence saved:', path)
        if record.get('error'):
            print('Detail:', record['error'])
        print('The key was not saved. Independent review of the actual response is still required.')
        print('Tell Codex that the helper finished; Codex can read the saved record without your key.')
        return 0 if record['status'] == 'STRUCTURAL PASS; HUMAN REVIEW PENDING' else 1
    finally:
        os.environ.pop('GENAI_API_KEY', None)
        key = None

if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, EOFError):
        print('\nCancelled; no key saved.')
        raise SystemExit(1)
