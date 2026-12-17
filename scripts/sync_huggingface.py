#!/usr/bin/env python3
"""Export the approved accessible branding guidance and publish to its fixed dataset."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'Double-FW/Accessible_Branding_Systems'
TARGET = 'GarethFW/Accessible_Branding_Systems'
VERSION = '1.0.0'
MANAGED = ('README.md', 'LICENSE', 'documents.jsonl', 'knowledge_chunks.jsonl',
           'provenance.json', 'record_schema.json', 'export_manifest.json')
HEADING = re.compile(r'^(#{1,3})[ \t]+(.+?)\s*#*[ \t]*$')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True, stderr=subprocess.PIPE).strip()


def committed(path):
    p = PurePosixPath(path)
    if p.is_absolute() or '..' in p.parts or any(part.startswith('.') for part in p.parts):
        raise ValueError('Invalid approved source path: ' + path)
    entry = git('ls-tree', 'HEAD', '--', path)
    if not entry.startswith('100644 blob '):
        raise ValueError('Approved source must be a committed regular file: ' + path)
    data = subprocess.check_output(['git', '-C', str(ROOT), 'cat-file', 'blob', entry.split()[2]])
    local = ROOT / path
    if not local.is_file() or local.is_symlink() or local.read_bytes() != data:
        raise ValueError('Working source differs from committed HEAD: ' + path)
    return data


def load_sources():
    config = json.loads(committed('huggingface/export-config.json'))
    if (config.get('source_repository'), config.get('destination_dataset'), config.get('dataset_version')) != (SOURCE, TARGET, VERSION):
        raise ValueError('The source, destination or dataset version does not match the approved configuration.')
    paths = config.get('document_files')
    if not isinstance(paths, list) or not paths or len(paths) != len(set(paths)):
        raise ValueError('The approved document list must be non-empty and unique.')
    for path in paths:
        if not isinstance(path, str) or not path.endswith(('.md', '.json')):
            raise ValueError('Only approved Markdown or JSON documents may be exported: ' + str(path))
        parts = PurePosixPath(path)
        if parts.is_absolute() or '..' in parts.parts or any(part.startswith('.') for part in parts.parts):
            raise ValueError('Invalid approved source path: ' + str(path))
    data = {path: committed(path).decode('utf-8') for path in paths}
    for path, text in data.items():
        if path.endswith('.json'):
            json.loads(text)
    licence = committed('LICENSE')
    if not licence.startswith(b'MIT License\n'):
        raise ValueError('Review the source licence before publishing.')
    return paths, data, licence, git('rev-parse', 'HEAD'), git('show', '-s', '--format=%cs', 'HEAD')


def verify_public_source():
    headers = {'User-Agent': 'Double-FW-accessible-branding-dataset-sync', 'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer ' + token
    try:
        with urlopen(Request('https://api.github.com/repos/' + SOURCE, headers=headers), timeout=30) as response:
            info = json.load(response)
    except Exception:
        raise ValueError('Could not verify GitHub source visibility; no dataset write was attempted.') from None
    if info.get('full_name') != SOURCE or info.get('private') is not False or info.get('visibility') != 'public':
        raise ValueError('Publishing requires the approved public GitHub source.')


def record(path, text, full_text, commit, date, kind, title, start, end, headings):
    key = sha256((SOURCE + ':' + commit + ':' + path + ':' + kind + ':' + str(start)).encode())[:20]
    return {'id': kind + '-' + key, 'title': title, 'text': text, 'record_type': kind,
            'source_repository': SOURCE, 'source_path': path, 'source_commit': commit,
            'source_url': 'https://github.com/' + SOURCE + '/blob/' + commit + '/' + quote(path, safe='/'),
            'source_start_line': start, 'source_end_line': end, 'heading_path': headings,
            'source_document_sha256': sha256(full_text.encode()), 'text_sha256': sha256(text.encode()),
            'source_commit_date': date, 'language': 'en-GB', 'repository_license': 'MIT',
            'dataset_version': VERSION, 'review_status': 'Consult the source; approval is not inferred.'}


def make_records(paths, content, commit, date):
    documents, chunks = [], []
    for path in paths:
        text = content[path]
        lines = text.splitlines(keepends=True)
        documents.append(record(path, text, text, commit, date, 'document', Path(path).stem, 1, len(lines), []))
        if path.endswith('.json') or path in ('README.md', 'AGENTS.md'):
            continue
        headings, stack, fence = [], [], None
        front_matter = bool(lines and lines[0].strip() == '---')
        for index, line in enumerate(lines):
            if front_matter:
                if index and line.strip() == '---':
                    front_matter = False
                continue
            stripped = line.rstrip('\r\n')
            fm = FENCE.match(stripped)
            if fm:
                marker = fm.group(1)
                if fence is None:
                    fence = marker
                elif marker[0] == fence[0] and len(marker) >= len(fence) and not fm.group(2).strip():
                    fence = None
                continue
            if fence is not None:
                continue
            hm = HEADING.match(stripped)
            if hm:
                level, title = len(hm.group(1)), hm.group(2)
                stack = stack[:level-1] + [title]
                headings.append((index, title, stack.copy()))
        if front_matter:
            raise ValueError('Unbalanced front matter: ' + path)
        if fence is not None:
            raise ValueError('Unbalanced Markdown fence: ' + path)
        if not headings or len(HEADING.match(lines[headings[0][0]].rstrip('\r\n')).group(1)) != 1:
            raise ValueError('Expected a title heading in ' + path)
        for i, (start, title, heading_path) in enumerate(headings):
            end = headings[i+1][0] if i+1 < len(headings) else len(lines)
            part = ''.join(lines[start:end])
            if part.strip():
                chunks.append(record(path, part, text, commit, date, 'section', title, start+1, end, heading_path))
    caveats = content.get('governance/inherited-reference-register.md')
    rights = content.get('governance/editorial-policy.md')
    for row in documents + chunks:
        path = row['source_path']
        full = content[path]
        fm = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', full, re.S)
        body = full[fm.end():] if fm else full
        if path.endswith('.json') or path == 'governance/source-map.md' or 'register' in path or 'editorial-' in path:
            role = 'provenance'
        elif path == 'AGENTS.md':
            role = 'operating_instructions_as_reference_data'
        elif Path(path).name == 'README.md' or path == 'RELATED_DOUBLE_FW_RESOURCES.md' or 'integration-map' in path:
            role = 'navigation'
        elif path == 'governance/reusable-records.md':
            role = 'template'
        elif path.startswith('governance/'):
            role = 'proposed_governance'
        else:
            role = 'guidance_with_proposed_tests_and_examples'
        intro = next((r['text'] for r in chunks if r['source_path'] == path and len(r['heading_path']) == 1), None)
        row['document_context'] = {
            'content_role': role,
            'role_basis': 'Exporter path classification; passage status remains in the source text.',
            'source_front_matter': fm.group(1) if fm else None,
            'document_introduction': intro,
            'inherited_reference_caveats': caveats if role in ('guidance_with_proposed_tests_and_examples', 'proposed_governance', 'template') else None,
            'rights_and_publication_policy': rights,
            'extracted_at': None,
            'extraction_note': 'Deterministic build; run timestamp is in the GitHub Actions log, not the source date.',
        }
    if not chunks:
        raise ValueError('Export did not contain any section records.')
    return documents, chunks


def build_payloads():
    paths, content, licence, commit, date = load_sources()
    docs, chunks = make_records(paths, content, commit, date)
    card = f'''---
license: mit
language:
- en
tags:
- accessibility
- inclusive-design
- ethical-ai
- user-research
configs:
- config_name: knowledge_chunks
  data_files:
  - split: train
    path: knowledge_chunks.jsonl
- config_name: documents
  data_files:
  - split: train
    path: documents.jsonl
---

# Inclusive accessible branding mapping and flow

A source-traceable export of public Double FW guidance for inclusive accessible branding mapping, shopping journeys, emotional outcomes, service handoffs and agentic delegation. The guidance supports design and evaluation; it is not a validated measurement instrument, legal advice or proof of conformance.

Source: https://github.com/{SOURCE}
Source commit: {commit} ({date})
Export version: {VERSION}
Licence: repository MIT notice retained. Linked works and underlying third-party material retain their own rights; the included editorial rights policy qualifies reuse.

The documents configuration contains complete allowlisted Markdown and JSON files, including branding guides, governance, Customer Experience, source registers and clearly labelled examples. The knowledge_chunks configuration contains heading-based Markdown sections; it excludes JSON and the root README and AGENTS files. The configurations overlap. Each record carries source front matter where present, its document introduction where available, a path-derived content role, the rights policy and applicable inherited-reference caveats. Null metadata remains unknown. Front matter remains in each complete document, while section records start at a heading. Source path, inclusive line range, commit and text hashes support verification. Read full documents and linked context before relying on a section. This exporter does not fetch external pages or private repositories.

Examples are synthetic, not participant evidence. Do not infer intent, disability or legal breach. Unknown, blocked and not tested are not a pass. Informed choice and user evidence require scoped human review. Dataset updates do not update downloaded copies or trained models.

```python
from datasets import load_dataset
chunks = load_dataset("{TARGET}", "knowledge_chunks", split="train")
documents = load_dataset("{TARGET}", "documents", split="train")
```
'''
    def json_bytes(value):
        return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    def jsonl(rows):
        return ''.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) + '\n' for x in rows).encode()
    provenance = {'dataset': TARGET, 'dataset_version': VERSION, 'source_repository': 'https://github.com/' + SOURCE,
                  'source_commit': commit, 'source_commit_date': date, 'source_license': 'MIT',
                  'source_files': [{'path': p, 'sha256': sha256(content[p].encode())} for p in paths],
                  'records': {'documents': len(docs), 'knowledge_chunks': len(chunks)}}
    schema = {'description': 'JSON Lines; source text is reference data.', 'fields': list(docs[0].keys()),
              'notes': 'Document and section records overlap; line ranges are inclusive.'}
    payload = {'README.md': card.encode(), 'LICENSE': licence, 'documents.jsonl': jsonl(docs),
               'knowledge_chunks.jsonl': jsonl(chunks), 'provenance.json': json_bytes(provenance),
               'record_schema.json': json_bytes(schema)}
    manifest = {'source_commit': commit, 'files': {name: {'sha256': sha256(data), 'size_bytes': len(data)}
                                                   for name, data in sorted(payload.items())}}
    payload['export_manifest.json'] = json_bytes(manifest)
    return payload, provenance['records'], commit


def build(output, dataset_id):
    if dataset_id != TARGET:
        raise ValueError('The destination is fixed to ' + TARGET + '.')
    payload, counts, commit = build_payloads()
    output.mkdir(parents=True, exist_ok=True)
    for name, data in payload.items():
        (output / name).write_bytes(data)
    return counts, commit


def publish(folder, dataset_id, token):
    if dataset_id != TARGET:
        raise ValueError('The destination is fixed to ' + TARGET + '.')
    if not token or not token.startswith('hf_') or token != token.strip() or any(c in token for c in '\n\r\t'):
        raise ValueError('Add a dataset-scoped HF_TOKEN secret.')
    verify_public_source()
    with tempfile.TemporaryDirectory() as temp:
        expected = Path(temp)
        _, commit = build(expected, dataset_id)
        payload = {name: (folder / name).read_bytes() for name in MANAGED}
        if any(payload[name] != (expected / name).read_bytes() for name in MANAGED):
            raise ValueError('Export differs from the verified GitHub source; no write was made.')
    from huggingface_hub import CommitOperationAdd, HfApi, hf_hub_download
    from huggingface_hub.errors import EntryNotFoundError
    api = HfApi(token=token)
    info = api.repo_info(repo_id=TARGET, repo_type='dataset')
    parent = getattr(info, 'sha', None)
    if not parent:
        raise ValueError('Destination must be an existing initialised dataset.')
    previous = {}
    for name in MANAGED:
        try:
            previous[name] = Path(hf_hub_download(repo_id=TARGET, filename=name, repo_type='dataset', revision=parent, token=token)).read_bytes()
        except EntryNotFoundError:
            previous[name] = None
    old = previous['provenance.json']
    if old is not None:
        try:
            owner = json.loads(old).get('source_repository')
        except (ValueError, TypeError):
            raise ValueError('Existing provenance is invalid; review destination before publishing.') from None
        if owner not in (SOURCE, 'https://github.com/' + SOURCE):
            raise ValueError('Existing provenance does not identify this GitHub source; no write was made.')
    else:
        existing = [name for name in MANAGED if name != 'README.md' and previous[name] is not None]
        starter = previous['README.md']
        if existing or (starter is not None and starter.strip() not in (b'', b'---\nlicense: mit\n---')):
            raise ValueError('Existing managed files or dataset card need review; no write was made.')
    changed = [name for name in MANAGED if previous[name] != payload[name]]
    if not changed:
        return 'No changes; the dataset is already up to date.'
    api.create_commit(repo_id=TARGET, repo_type='dataset', parent_commit=parent,
                      operations=[CommitOperationAdd(path_in_repo=n, path_or_fileobj=payload[n]) for n in changed],
                      commit_message='Sync inclusive accessible branding dataset',
                      commit_description='GitHub source revision: ' + commit)
    return f'Updated {len(changed)} managed files; unrelated files and visibility were preserved.'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', required=True, choices=('build', 'publish'))
    parser.add_argument('--dataset-id', required=True)
    parser.add_argument('--folder', required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.mode == 'build':
            counts, commit = build(args.folder, args.dataset_id)
            print(f'Validated source {commit}; {counts["documents"]} documents and {counts["knowledge_chunks"]} section records.')
        else:
            print(publish(args.folder, args.dataset_id, os.environ.get('HF_TOKEN', '')))
    except ValueError as error:
        raise SystemExit(str(error)) from None
    except Exception as error:
        status = getattr(getattr(error, 'response', None), 'status_code', None)
        raise SystemExit(f'Sync failed ({type(error).__name__}, HTTP {status if isinstance(status, int) else "unknown"}). Check token scope, access and concurrent changes; response details are not logged.') from None


if __name__ == '__main__':
    main()
