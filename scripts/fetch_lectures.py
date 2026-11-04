#!/usr/bin/env python3
"""Archive the official MIT 18.06 lecture captions without rewriting their text."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from html import unescape
from pathlib import Path
import json
import re
import time
from urllib.parse import urljoin
from urllib.request import Request, urlopen
import base64

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://ocw.mit.edu'
COURSE = BASE + '/courses/18-06-linear-algebra-spring-2010/'
SOURCES = ROOT / 'sources'


def fetch(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'PersonalStudyPage/1.0'}), timeout=45) as response:
                return response.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def seconds(stamp):
    parts = [float(x) for x in stamp.split(':')]
    return sum(value * 60 ** i for i, value in enumerate(reversed(parts)))


def parse_vtt(raw):
    cues = []
    for block in re.split(r'\n\s*\n', raw.replace('\r\n', '\n').strip()):
        lines = block.splitlines()
        timing = next((i for i, line in enumerate(lines) if ' --> ' in line), None)
        if timing is None:
            continue
        match = re.match(r'([\d:.]+)\s+-->\s+([\d:.]+)', lines[timing])
        if not match:
            raise ValueError('Invalid cue timing: ' + lines[timing])
        # Strip caption markup only; retain spelling, punctuation, and cue order.
        text = unescape(re.sub(r'<[^>]*>', '', '\n'.join(lines[timing + 1:])))
        if text.strip():
            cues.append({'start': seconds(match[1]), 'end': seconds(match[2]), 'text': text})
    if not cues:
        raise ValueError('No transcript cues found')
    return cues


def lecture(item):
    href, title, video_id = item
    label = re.match(r'Lecture (\d+b?):', title).group(1)
    resource = urljoin(BASE, href)
    page_path = SOURCES / f'lecture-{label}.html'
    page = page_path.read_bytes() if page_path.exists() else fetch(resource)
    page_path.write_bytes(page)
    markup = page.decode('utf-8')
    tracks = re.findall(r'<track\b[^>]*\bsrc="([^"]+)"[^>]*>', markup)
    if not tracks:
        raise ValueError(f'No official captions for {title}')
    vtt_url = urljoin(BASE, unescape(tracks[0]))
    caption_path = SOURCES / f'lecture-{label}.vtt'
    raw = caption_path.read_bytes() if caption_path.exists() else fetch(vtt_url)
    caption_path.write_bytes(raw)
    cues = parse_vtt(raw.decode('utf-8-sig'))
    poster_path = SOURCES / f'lecture-{label}.jpg'
    if not poster_path.exists():
        poster_path.write_bytes(fetch(f'https://i.ytimg.com/vi/{video_id}/hqdefault.jpg'))
    pdf_match = re.search(r'data-transcriptlink\s*=\s*"([^"]+)"', markup)
    video_match = re.search(r'data-downloadlink\s*=\s*"([^"]+)"', markup)
    result = {
        'id': label,
        'title': title,
        'url': resource,
        'videoId': video_id,
        'videoUrl': unescape(video_match[1]).replace('http://', 'https://', 1) if video_match else None,
        'captionUrl': vtt_url,
        'transcriptPdf': urljoin(BASE, unescape(pdf_match[1])) if pdf_match else None,
        'captionSha256': sha256(raw).hexdigest(),
        'duration': cues[-1]['end'],
        'poster': 'data:image/jpeg;base64,' + base64.b64encode(poster_path.read_bytes()).decode('ascii'),
        'cues': cues,
    }
    print(f'{title}: {len(cues)} cues', flush=True)
    return result


def main():
    SOURCES.mkdir(parents=True, exist_ok=True)
    gallery_path = SOURCES / 'gallery.html'
    raw_gallery = gallery_path.read_bytes() if gallery_path.exists() else fetch(COURSE + 'video_galleries/video-lectures/')
    gallery_path.write_bytes(raw_gallery)
    gallery = raw_gallery.decode('utf-8')
    cards = re.findall(r'<a class="video-link" href="([^"]+)"[^>]*>(.*?)</a>', gallery, re.S)
    items = []
    for href, body in cards:
        title = unescape(re.search(r'<h5[^>]*>(.*?)</h5>', body, re.S)[1]).strip()
        match = re.search(r'/vi/([^/]+)/', body)
        if re.match(r'Lecture \d+b?:', title):
            items.append((href, title, match[1]))
    assert len(items) == 35, f'Expected 35 lectures, found {len(items)}'
    with ThreadPoolExecutor(max_workers=5) as pool:
        lectures = list(pool.map(lecture, items))
    course = {
        'title': 'Linear Algebra with Gilbert Strang',
        'course': '18.06 Linear Algebra, Spring 2010',
        'recorded': 'Fall 1999',
        'source': COURSE,
        'gallery': COURSE + 'video_galleries/video-lectures/',
        'license': 'https://creativecommons.org/licenses/by-nc-sa/4.0/',
        'retrievedAt': datetime.now(timezone.utc).isoformat(),
        'lectures': lectures,
    }
    (ROOT / 'course.json').write_text(json.dumps(course, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'Archived {len(lectures)} lectures and {sum(len(l["cues"]) for l in lectures)} official caption cues.')


if __name__ == '__main__':
    main()
