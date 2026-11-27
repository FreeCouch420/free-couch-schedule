#!/usr/bin/env python3
"""Publish the most recently uploaded GitHub batch of Free Couch schedule images.

A user can open the schedule-uploads directory in GitHub, use Add file ->
Upload files, and commit an entire week's images together. This build step
runs inside the Pages deployment, so no extra commits are needed.
Existing Windows folder-sync updates to site/media and site/data are preserved
when they are newer than the latest browser upload.
"""
from __future__ import annotations
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / 'site' / 'data' / 'schedules.json'
MEDIA_DIR = ROOT / 'site' / 'media'
UPLOAD_DIR = ROOT / 'schedule-uploads'
EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp', '.gif'}
MAX_IMAGES = 12
MAX_BYTES = 25 * 1024 * 1024

def git(*args: str) -> str:
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()

def latest_commit(path: str) -> str:
    return git('log', '-1', '--format=%H', '--', path)

def source_is_newer(upload_sha: str, data_sha: str) -> bool:
    if not data_sha:
        return True
    if upload_sha == data_sha:
        return False
    return subprocess.run(['git', 'merge-base', '--is-ancestor', data_sha, upload_sha],
                          cwd=ROOT).returncode == 0

def uploaded_batch(sha: str) -> list[Path]:
    # All files dropped in one GitHub browser upload are in a single commit.
    raw = subprocess.check_output(
        ['git', 'diff-tree', '--root', '--no-commit-id', '--name-only', '-r',
         '--diff-filter=AM', '-z', sha, '--', 'schedule-uploads/'], cwd=ROOT
    )
    paths = []
    for name in raw.split(b'\0'):
        if not name:
            continue
        path = ROOT / name.decode('utf-8')
        if path.parent != UPLOAD_DIR or path.suffix.lower() not in EXTENSIONS:
            continue
        if not path.is_file() or path.stat().st_size == 0:
            continue
        if path.stat().st_size > MAX_BYTES:
            raise ValueError(f'{path.name} is too large; maximum 25 MiB per image')
        paths.append(path)
    if len(paths) > MAX_IMAGES:
        raise ValueError(f'Maximum {MAX_IMAGES} schedule images in one upload batch')
    return sorted(paths, key=lambda p: [int(x) if x.isdigit() else x.casefold()
                                       for x in re.split(r'(\d+)', p.name)])

def build() -> None:
    upload_sha = latest_commit('schedule-uploads/')
    if not upload_sha:
        print('No browser uploads yet; preserving existing gallery.')
        return
    data_sha = latest_commit('site/data/schedules.json')
    if not source_is_newer(upload_sha, data_sha):
        print('PC folder sync is newer; preserving its published pictures.')
        return
    pictures = uploaded_batch(upload_sha)
    if not pictures:
        print('Most recent browser-upload commit has no pictures; preserving gallery.')
        return

    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    images = []
    for i, src in enumerate(pictures, start=1):
        ext = '.jpg' if src.suffix.lower() == '.jpeg' else src.suffix.lower()
        name = f'schedule_{i:02d}{ext}'
        shutil.copyfile(src, MEDIA_DIR / name)
        images.append('media/' + name)

    # Clean only the temporary deployment output, never the archived uploads.
    keep = {Path(name).name for name in images}
    for old in MEDIA_DIR.iterdir():
        if re.fullmatch(r'schedule_\d+\.(?:png|jpg|jpeg|webp|gif)', old.name, re.I):
            if old.name not in keep and old.is_file():
                old.unlink()

    feed = {
        'updatedAt': datetime.now(timezone.utc).isoformat(),
        'profileUrl': 'https://www.twitch.tv/Free_Couch_',
        'source': 'github_browser_upload',
        'items': [{'id': upload_sha[:12], 'date': '', 'postUrl': '', 'images': images}],
    }
    DATA_PATH.write_text(json.dumps(feed, indent=2) + '\n', encoding='utf-8')
    print(f'Gallery will publish {len(images)} image(s) from browser upload {upload_sha[:12]}:')
    for name in images:
        print(' - ' + name)

if __name__ == '__main__':
    build()
