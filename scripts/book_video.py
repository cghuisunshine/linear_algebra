"""Embed the shared section player so each reading edition stays portable."""
from pathlib import Path
from html import escape

WEB = Path(__file__).resolve().parents[1] / 'web'


def add_section_video(page, lecture):
    style = (WEB / 'section-video.css').read_text()
    script = (WEB / 'section-video.js').read_text()
    player = (f'<script data-lecture="{lecture["id"]}" '
              f'data-stream="{escape(lecture["videoUrl"])}" '
              f'data-youtube="{escape(lecture["videoId"])}">\n{script}</script>\n')
    page = page.replace('</style>', style + '</style>', 1)
    page = page.replace('function visit(node){', """function visit(node){
  if(node.classList?.contains('section-video'))return;""", 1)
    return page.replace('</main>\n', '</main>\n' + player, 1)
