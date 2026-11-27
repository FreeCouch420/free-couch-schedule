#!/usr/bin/env python3
"""Publish the latest Instagram post as an image or a gallery of its carousel media.
No hashtag needed. Keep last published data if the API or download fails.
"""
from __future__ import annotations
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
DATA = SITE / 'data' / 'schedules.json'
MEDIA = SITE / 'media'
CONFIG = json.loads((ROOT / 'settings.json').read_text('utf-8'))
MAX_IMAGES = min(max(int(CONFIG.get('maxImagesPerPost', 8)), 1), 12)
TOKEN = os.environ.get('INSTAGRAM_ACCESS_TOKEN', '').strip()
VERSION = os.environ.get('INSTAGRAM_GRAPH_VERSION', 'v25.0').strip()
IG_USER = os.environ.get('INSTAGRAM_USER_ID', 'me').strip() or 'me'
PROFILE = CONFIG.get('instagramProfileUrl', '').strip()

def request_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={'User-Agent':'FreeCouchLatestInstagram/2.0'})
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.load(response)

def get_media() -> list:
    if not TOKEN:
        raise RuntimeError('Missing INSTAGRAM_ACCESS_TOKEN. Gallery unchanged.')
    fields = 'id,media_type,media_url,thumbnail_url,permalink,timestamp,children{media_type,media_url,thumbnail_url}'
    path = urllib.parse.quote(IG_USER, safe='')
    params = urllib.parse.urlencode({'fields':fields,'limit':25,'access_token':TOKEN})
    result = request_json(f'https://graph.instagram.com/{VERSION}/{path}/media?{params}')
    if 'error' in result:
        raise RuntimeError('Meta API error: ' + str(result['error'].get('message','unknown')))
    posts = result.get('data', [])
    if not isinstance(posts, list):
        raise RuntimeError('Unexpected Instagram API response. Gallery unchanged.')
    return posts

def images_for(post: dict) -> list[str]:
    kind = str(post.get('media_type','')).upper()
    if kind == 'IMAGE':
        return [post['media_url']] if post.get('media_url') else []
    if kind == 'VIDEO':
        return [post['thumbnail_url']] if post.get('thumbnail_url') else []
    if kind == 'CAROUSEL_ALBUM':
        urls = []
        for child in post.get('children',{}).get('data',[]):
            ck = str(child.get('media_type','')).upper()
            url = child.get('media_url') if ck == 'IMAGE' else child.get('thumbnail_url') if ck == 'VIDEO' else None
            if url: urls.append(url)
        return urls[:MAX_IMAGES]
    return []

def download_media(url: str, basename: str) -> str:
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'https' or not parts.hostname:
        raise ValueError('Expected a secure Instagram media URL')
    req = urllib.request.Request(url, headers={'User-Agent':'FreeCouchLatestInstagram/2.0'})
    with urllib.request.urlopen(req, timeout=30) as response:
        mime = response.headers.get('Content-Type','').split(';')[0].strip().lower()
        exts = {'image/jpeg':'.jpg','image/png':'.png','image/webp':'.webp'}
        if mime not in exts: raise ValueError('Unsupported image type ' + mime)
        raw = response.read(12*1024*1024+1)
        if not raw or len(raw)>12*1024*1024: raise ValueError('Media size invalid')
    dest = MEDIA / (basename + exts[mime])
    MEDIA.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    return 'media/' + dest.name

def sync(posts: list) -> dict:
    # Select the newest post by timestamp, regardless of caption or media type.
    ordered = sorted(posts, key=lambda p: str(p.get('timestamp','')), reverse=True)
    items = []
    if ordered:
        post = ordered[0]
        urls = images_for(post)
        if not urls:
            raise RuntimeError('Newest post has no image/thumbnail; keeping previous gallery.')
        images = []
        for i,url in enumerate(urls):
            try:
                safe_id = re.sub(r'[^a-zA-Z0-9_-]','',str(post.get('id','post')))[:45]
                images.append(download_media(url, f'ig_{safe_id}_{i}'))
            except (urllib.error.URLError, ValueError, OSError) as error:
                print(f'Warning: latest image {i}: {error}', file=sys.stderr)
        if not images:
            raise RuntimeError('Failed to download latest post; keeping previous gallery.')
        items.append({'id':str(post.get('id','')),'date':str(post.get('timestamp',''))[:10],
                      'postUrl':post.get('permalink',''),'images':images})
    payload = {'updatedAt':dt.datetime.now(dt.timezone.utc).isoformat(),
               'profileUrl':PROFILE,'source':'newest_instagram_post','items':items}
    DATA.parent.mkdir(parents=True,exist_ok=True)
    DATA.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    referenced = {Path(s).name for item in items for s in item['images']}
    for file in MEDIA.glob('ig_*'):
        if file.is_file() and file.name not in referenced: file.unlink()
    return payload

if __name__=='__main__':
    try:
        result = sync(get_media())
        print(f'Published {len(result["items"])} latest Instagram post(s)')
    except Exception as error:
        print('ERROR: '+str(error),file=sys.stderr)
        sys.exit(1)
