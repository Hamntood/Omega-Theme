"""Draws the Omega Files icon theme: original SVGs on a 16 px grid.
Folders are two-tone blue; files are rounded tiles with a white glyph. usage: python tools/icons.py"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'icons')

TILE = {  # top, bottom, glyph
    'blue': ('#4aa5ff', '#0a6fea', '#fff'), 'sky': ('#62d2f7', '#149fd2', '#fff'), 'teal': ('#4fd3c4', '#12998e', '#fff'),
    'green': ('#58dd7c', '#22a846', '#fff'), 'yellow': ('#ffdc55', '#f5b400', '#3b2b00'), 'orange': ('#ffb145', '#f07c00', '#fff'),
    'red': ('#ff7169', '#e2322a', '#fff'), 'pink': ('#ff7a9f', '#ec2a5c', '#fff'), 'purple': ('#cd83ff', '#9440dc', '#fff'),
    'indigo': ('#8583ff', '#4a47d3', '#fff'), 'gray': ('#9d9da7', '#6a6a74', '#fff'), 'dark': ('#565861', '#2d2f36', '#fff'),
}
LETTER = {  # strokes in a unit box, y down
    'T': 'M0 0L1 0M.5 0L.5 1', 'S': 'M.97 .14C.75 -.06 .06 -.08 .04 .26C.02 .58 .99 .42 .97 .75C.95 1.08 .2 1.06 0 .85',
    'J': 'M.85 0L.85 .7C.85 1.06 .12 1.1 0 .76', 'P': 'M.05 1L.05 0L.52 0C1.1 0 1.1 .57 .52 .57L.05 .57',
    'R': 'M.05 1L.05 0L.52 0C1.08 0 1.08 .55 .52 .55L.05 .55M.52 .55L.98 1', 'A': 'M0 1L.5 0L1 1M.17 .67L.83 .67',
    'C': 'M.96 .17C.7 -.12 0 -.08 0 .5C0 1.08 .7 1.12 .96 .83', 'G': 'M.96 .17C.7 -.12 0 -.08 0 .5C0 1.1 .97 1.14 .97 .55L.6 .55',
    'I': 'M.5 0L.5 1', 'V': 'M0 0L.5 1L1 0', 'M': 'M0 1L0 0L.5 .62L1 0L1 1',
    'i': 'M.5 .36L.5 1M.5 .02L.5 .05', 'o': 'M.5 .34C-.14 .34 -.14 1 .5 1C1.14 1 1.14 .34 .5 .34',
    'e': 'M.02 .66L.96 .66C.96 .2 .02 .22 .02 .67C.02 1.12 .72 1.08 .9 .88', 's': 'M.9 .42C.7 .26 .1 .28 .1 .5C.1 .74 .92 .6 .92 .83C.92 1.08 .2 1.04 .02 .9',
    'd': 'M.95 0L.95 1M.95 .66C.95 .2 .02 .2 .02 .67C.02 1.14 .95 1.12 .95 .68', 'y': 'M.02 .34L.5 1M.98 .34L.42 1.24C.36 1.36 .2 1.38 .08 1.34',
}


def fit(path, x, y, sx, sy):
    """scale a unit-box path (absolute M/L/C only) onto the pixel grid"""
    out = []
    for cmd, args in re.findall(r'([MLC])([^MLC]*)', path):
        n = [float(v) for v in args.split()]
        out.append(cmd + ' '.join(f'{v * (sx if i % 2 == 0 else sy) + (x if i % 2 == 0 else y):.2f}'.rstrip('0').rstrip('.') for i, v in enumerate(n)))
    return ''.join(out)


def stroke(d, w=1.25, c='G', extra=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def fill(d, c='G', extra=''):
    return f'<path d="{d}" fill="{c}"{extra}/>'


def two(a, b, wa=3.1, wb=3.1, gap=1.5, w=1.25, top=5.1, h=5.8):
    x = 8 - (wa + gap + wb) / 2
    return stroke(fit(LETTER[a], x, top, wa, h), w) + stroke(fit(LETTER[b], x + wa + gap, top, wb, h), w)


GLYPH = {
    'ts': two('T', 'S'), 'js': two('J', 'S', 2.7, 3.1, 1.6), 'py': two('P', 'y', 3, 2.9, 1.3, top=4.4, h=5.6), 'go': two('G', 'o', 3.4, 3.2, 1.3),
    'rs': two('R', 's', 3.1, 2.8, 1.4), 'c': stroke(fit(LETTER['C'], 5.4, 4.7, 5, 6.6), 1.4), 'vue': stroke(fit(LETTER['V'], 4.8, 5, 6.4, 6), 1.5),
    'ai': two('A', 'i', 4.1, 1, 1.5), 'ps': two('P', 's', 3.1, 2.9, 1.4), 'ae': two('A', 'e', 3.7, 3.1, 1), 'id': two('I', 'd', 1, 3.3, 1.7),
    'font': stroke(fit(LETTER['A'], 4.9, 4.5, 6.2, 7), 1.4),
    'react': ''.join(f'<ellipse cx="8" cy="8" rx="4.9" ry="1.95" fill="none" stroke="G" stroke-width=".95" transform="rotate({r} 8 8)"/>' for r in (0, 60, 120)) + '<circle cx="8" cy="8" r="1.05" fill="G"/>',
    'braces': stroke('M6.5 4.3C5 4.3 5.6 6.2 5.2 7.2C5 7.7 4.4 8 4 8C4.4 8 5 8.3 5.2 8.8C5.6 9.8 5 11.7 6.5 11.7M9.5 4.3C11 4.3 10.4 6.2 10.8 7.2C11 7.7 11.6 8 12 8C11.6 8 11 8.3 10.8 8.8C10.4 9.8 11 11.7 9.5 11.7', 1.2),
    'tag': stroke('M5.6 5.5L3.4 8L5.6 10.5M10.4 5.5L12.6 8L10.4 10.5M8.9 4.7L7.1 11.3', 1.2),
    'hash': stroke('M6.7 4.3L5.7 11.7M10.3 4.3L9.3 11.7M4.2 6.5L12 6.5M4 9.5L11.8 9.5', 1.2),
    'prompt': stroke('M4.4 5.4L7 8L4.4 10.6M8.4 10.8L11.6 10.8', 1.4),
    'md': stroke('M3.6 10.6L3.6 5.4L5.7 8L7.8 5.4L7.8 10.6M11 5.4L11 10.4M9.3 8.8L11 10.6L12.7 8.8', 1.2),
    'info': stroke('M8 7.4L8 11.6', 1.7) + '<circle cx="8" cy="4.7" r="1.05" fill="G"/>',
    'image': '<circle cx="10.7" cy="5.6" r="1.25" fill="G"/>' + fill('M3.2 11.3L6.4 6.9C6.6 6.6 7 6.6 7.2 6.9L9 9.3L9.9 8.2C10.1 7.9 10.5 7.9 10.7 8.2L12.8 11.3C13 11.6 12.8 11.9 12.5 11.9L3.5 11.9C3.2 11.9 3 11.6 3.2 11.3Z'),
    'vector': stroke('M4.2 11.2C4.2 7.6 11.8 8.4 11.8 4.8', 1.2) + '<rect x="2.9" y="9.9" width="2.6" height="2.6" rx=".5" fill="G"/><rect x="10.5" y="3.5" width="2.6" height="2.6" rx=".5" fill="G"/>',
    'play': fill('M6 4.9C6 4.4 6.5 4.1 6.9 4.4L11.7 7.5C12.1 7.7 12.1 8.3 11.7 8.5L6.9 11.6C6.5 11.9 6 11.6 6 11.1Z'),
    'note': stroke('M6.7 10.8L6.7 4.9L11.2 4L11.2 9.8', 1.2) + '<ellipse cx="5.4" cy="10.9" rx="1.55" ry="1.2" fill="G"/><ellipse cx="9.9" cy="10" rx="1.55" ry="1.2" fill="G"/>',
    'lines': stroke('M4.3 5L11.7 5M4.3 8L11.7 8M4.3 11L8.8 11', 1.3),
    'page': stroke('M5 3.9L8.9 3.9L11.2 6.2L11.2 12.1L5 12.1ZM8.8 4L8.8 6.4L11.1 6.4M6.7 8.6L9.5 8.6M6.7 10.3L9.5 10.3', 1),
    'grid': stroke('M4 4.6L12 4.6L12 11.4L4 11.4ZM4 6.9L12 6.9M4 9.15L12 9.15M7 4.6L7 11.4', 1),
    'chart': stroke('M5 11.4L5 8.4M8 11.4L8 4.8M11 11.4L11 6.8', 1.9),
    'zip': stroke('M8 3.6L8 9', 1.5, extra=' stroke-dasharray=".01 1.8"') + '<rect x="6.7" y="9.2" width="2.6" height="3.2" rx=".9" fill="none" stroke="G" stroke-width="1.05"/>',
    'db': stroke('M4.3 5.2C4.3 3.4 11.7 3.4 11.7 5.2C11.7 7 4.3 7 4.3 5.2L4.3 10.8C4.3 12.6 11.7 12.6 11.7 10.8L11.7 5.2M4.3 8C4.3 9.8 11.7 9.8 11.7 8', 1.1),
    'lock': stroke('M5.9 7.3L5.9 5.9C5.9 3.2 10.1 3.2 10.1 5.9L10.1 7.3', 1.25) + '<rect x="4.4" y="7.1" width="7.2" height="5.2" rx="1.3" fill="G"/>',
    'key': '<circle cx="5.7" cy="8" r="2" fill="none" stroke="G" stroke-width="1.35"/>' + stroke('M7.8 8L12.5 8L12.5 9.9M10.3 8L10.3 9.5', 1.35),
    'branch': stroke('M5.6 5.9L5.6 10.1M10.4 5.9C10.4 8 5.6 7.4 5.6 9.6', 1.15) + ''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="G"/>' for x, y in ((5.6, 4.6), (10.4, 4.6), (5.6, 11.4))),
    'boxes': ''.join(f'<rect x="{x}" y="{y}" width="2.4" height="2.4" rx=".45" fill="G"/>' for x, y in ((3.7, 8.7), (6.8, 8.7), (9.9, 8.7), (6.8, 5.6), (9.9, 5.6))),
    'sliders': stroke('M4 5.6L12 5.6M4 10.4L12 10.4', 1.15) + '<circle cx="9.7" cy="5.6" r="1.65" fill="G"/><circle cx="6.3" cy="10.4" r="1.65" fill="G"/>',
    'cube': stroke('M8 3.6L11.9 5.7L11.9 10.3L8 12.4L4.1 10.3L4.1 5.7ZM4.2 5.8L8 7.9L11.8 5.8M8 7.9L8 12.2', 1.05),
    'check': stroke('M4.6 8.3L7 10.7L11.5 5.5', 1.7),
    'seal': '<circle cx="8" cy="6.5" r="2.7" fill="none" stroke="G" stroke-width="1.25"/>' + stroke('M6.5 8.9L5.9 12.3L8 11.1L10.1 12.3L9.5 8.9', 1.15),
    'globe': '<circle cx="8" cy="8" r="4.3" fill="none" stroke="G" stroke-width="1.05"/><ellipse cx="8" cy="8" rx="1.9" ry="4.3" fill="none" stroke="G" stroke-width=".95"/>' + stroke('M3.8 8L12.2 8', .95),
    'app': ''.join(f'<rect x="{x}" y="{y}" width="3.2" height="3.2" rx=".9" fill="G"/>' for x in (4.3, 8.5) for y in (4.3, 8.5)),
    'cup': stroke('M4.4 6.6L10.2 6.6L10.2 9.2C10.2 11.9 4.4 11.9 4.4 9.2ZM10.4 7.3C12.4 7.2 12.4 9.5 10.3 9.5M6.2 4.8L6.2 4M8.4 4.8L8.4 4', 1.15),
}


def tile(color, glyph):
    t, b, g = TILE[color]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox=".7 .7 14.6 14.6"><defs>'
            f'<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".45" stop-color="#fff" stop-opacity=".06"/></linearGradient></defs>'
            '<rect x="1" y="1" width="14" height="14" rx="3.5" fill="url(#a)"/><rect x="1.3" y="1.3" width="13.4" height="13.4" rx="3.2" fill="none" stroke="url(#b)" stroke-width=".6"/>'
            + GLYPH[glyph].replace('"G"', f'"{g}"') + '</svg>')


FOLDER = {'blue': ('#2b86e6', '#1a6fd0', '#8ed2ff', '#3b9df6', '#0f5cb3'), 'gray': ('#73747e', '#5e5f69', '#b4b5bf', '#888993', '#4b4c55')}
MARK = {  # embossed folder symbols, centred on (8, 9.6)
    'code': 'M6.6 7.9L4.9 9.6L6.6 11.3M9.4 7.9L11.1 9.6L9.4 11.3', 'lines': 'M5.7 8.2L10.3 8.2M5.7 9.7L10.3 9.7M5.7 11.2L8.6 11.2',
    'check': 'M5.8 9.7L7.4 11.2L10.3 7.9', 'prompt': 'M6 8L7.7 9.6L6 11.2M8.6 11.2L10.4 11.2', 'image': 'M5 11.3L7.1 8.5L8.6 10.3L9.3 9.5L11 11.3Z',
    'grid': 'M5.9 7.9L7.3 7.9L7.3 9L5.9 9ZM8.7 7.9L10.1 7.9L10.1 9L8.7 9ZM5.9 10.3L7.3 10.3L7.3 11.4L5.9 11.4ZM8.7 10.3L10.1 10.3L10.1 11.4L8.7 11.4Z',
    'sliders': 'M5.6 8.5L10.4 8.5M5.6 10.9L10.4 10.9M9 7.8L9 9.2M7 10.2L7 11.6',
}


def folder(color, opened=False, mark=None):
    b1, b2, f1, f2, ink = FOLDER[color]
    front = ('M3.75 7.05C3.95 6.4 4.5 6 5.15 6L14.35 6C15.2 6 15.75 6.8 15.5 7.6L13.95 12.45C13.75 13.15 13.15 13.6 12.45 13.6L2.6 13.6C2 13.6 1.6 13.4 1.35 13.05C1.6 13.2 2.05 12.9 2.2 12.4Z' if opened else
             'M1 6.7C1 5.9 1.6 5.3 2.4 5.3L13.6 5.3C14.4 5.3 15 5.9 15 6.7L15 12.1C15 13 14.4 13.6 13.5 13.6L2.5 13.6C1.6 13.6 1 13 1 12.1Z')
    shine = 'M4.5 6.65L14.6 6.65' if opened else 'M2.3 5.85L13.7 5.85'
    s = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox=".7 .7 14.6 14.6"><defs>'
         f'<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></linearGradient>'
         f'<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{f1}"/><stop offset="1" stop-color="{f2}"/></linearGradient></defs>'
         '<path d="M1 4C1 3.1 1.6 2.5 2.5 2.5L5.5 2.5C6 2.5 6.4 2.7 6.7 3L7.5 3.8L13.5 3.8C14.4 3.8 15 4.4 15 5.3L15 11L1 12.4Z" fill="url(#a)"/>'
         f'<path d="{front}" fill="url(#b)"/>' + stroke(shine, .55, '#fff', ' stroke-opacity=".55"'))
    if mark:
        shift = ' transform="translate(.9 .3)"' if opened else ''
        s += stroke(MARK[mark], 1.05, ink, shift)
    return s + '</svg>'


FILES = {  # name: (tile, glyph, extensions, file names)
    'typescript': ('blue', 'ts', 'ts mts cts', ''), 'types': ('gray', 'ts', 'd.ts d.mts d.cts', ''), 'javascript': ('yellow', 'js', 'js mjs cjs', ''),
    'react': ('sky', 'react', 'tsx jsx', ''), 'test': ('green', 'check', 'test.ts test.tsx test.js test.jsx test.mjs spec.ts spec.tsx spec.js spec.jsx', ''),
    'json': ('orange', 'braces', 'json jsonc json5 jsonl', ''), 'package': ('red', 'cube', '', 'package.json bun.lock bunfig.toml'),
    'markdown': ('indigo', 'md', 'md mdx markdown', ''), 'readme': ('blue', 'info', '', 'readme.md readme readme.txt'),
    'html': ('orange', 'tag', 'html htm xhtml', ''), 'xml': ('gray', 'tag', 'xml plist xaml', ''), 'css': ('purple', 'hash', 'css scss sass less pcss', ''),
    'python': ('teal', 'py', 'py pyi pyw ipynb', ''), 'rust': ('orange', 'rs', 'rs', ''), 'go': ('sky', 'go', 'go', ''), 'c': ('indigo', 'c', 'c h cc cpp cxx hpp hh cs m mm', ''),
    'java': ('red', 'cup', 'java jar kt kts', ''), 'vue': ('green', 'vue', 'vue', ''), 'code': ('indigo', 'tag', 'php rb swift dart lua svelte astro jsx.snap jsxbin', ''),
    'shell': ('dark', 'prompt', 'sh bash zsh fish ps1 psm1 bat cmd', 'makefile justfile'), 'image': ('green', 'image', 'png jpg jpeg webp gif avif bmp ico icns heic heif tif tiff exr raw', ''),
    'vector': ('orange', 'vector', 'svg eps', ''), 'video': ('purple', 'play', 'mp4 mov webm mkv avi m4v mxf', ''), 'audio': ('pink', 'note', 'mp3 wav m4a aac flac ogg aif aiff', ''),
    'pdf': ('red', 'page', 'pdf', ''), 'document': ('blue', 'lines', 'doc docx rtf odt pages', ''), 'sheet': ('green', 'grid', 'xls xlsx csv tsv ods numbers', ''),
    'slides': ('orange', 'chart', 'ppt pptx odp key', ''), 'text': ('gray', 'lines', 'txt log', ''), 'archive': ('gray', 'zip', 'zip rar 7z tar gz tgz bz2 xz', ''),
    'font': ('dark', 'font', 'ttf otf woff woff2 ttc', ''), 'database': ('teal', 'db', 'sql db sqlite sqlite3 db3 prisma', ''),
    'lock': ('gray', 'lock', 'lock', 'package-lock.json pnpm-lock.yaml yarn.lock cargo.lock poetry.lock uv.lock'),
    'env': ('yellow', 'key', 'env pem crt cer p12 pfx', '.env .env.local .env.example .env.development .env.production .env.test'),
    'git': ('red', 'branch', 'diff patch', '.gitignore .gitattributes .gitmodules .gitkeep codeowners'), 'docker': ('blue', 'boxes', 'dockerfile', 'dockerfile docker-compose.yml docker-compose.yaml compose.yml compose.yaml .dockerignore'),
    'config': ('gray', 'sliders', 'yaml yml toml ini cfg conf config.ts config.js config.mjs config.cjs', 'tsconfig.json jsconfig.json .editorconfig .prettierrc .npmrc .nvmrc .eslintrc .eslintrc.json biome.json turbo.json vercel.json components.json'),
    'license': ('yellow', 'seal', '', 'license license.md license.txt copying notice'), 'link': ('blue', 'globe', 'url webloc', ''),
    'app': ('dark', 'app', 'exe msi dmg pkg apk ipa appx dll', ''), 'model3d': ('teal', 'cube', 'glb gltf obj fbx stl usdz blend c4d 3ds', ''),
    'illustrator': ('orange', 'ai', 'ai ait', ''), 'photoshop': ('blue', 'ps', 'psd psb', ''), 'aftereffects': ('purple', 'ae', 'aep aet prproj mogrt', ''), 'indesign': ('pink', 'id', 'indd indt idml', ''),
}
FOLDERS = {
    'code': 'src app lib packages core server client api', 'lines': 'docs doc documentation content notes', 'check': 'tests test __tests__ spec e2e',
    'prompt': 'scripts bin tools', 'image': 'assets images img media public static icons fonts photos', 'grid': 'components ui widgets modules', 'sliders': 'config configs settings',
}
QUIET = 'node_modules dist build out target vendor coverage tmp temp .git .github .vscode .idea .cache .next .turbo .vercel .claude .orca .venv venv __pycache__'


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)

    def save(name, svg):
        with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf8', newline=chr(10)) as f:
            f.write(svg)
        return f'icons/{name}.svg'

    page = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox=".7 .7 14.6 14.6"><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdfdff"/>'
            '<stop offset="1" stop-color="#d9dae2"/></linearGradient></defs><path d="M3 2.7C3 1.9 3.6 1.3 4.4 1.3L9.3 1.3L13 5L13 13.3C13 14.1 12.4 14.7 11.6 14.7L4.4 14.7C3.6 14.7 3 14.1 3 13.3Z" fill="url(#a)" stroke="#8f909b" stroke-width=".5"/>'
            '<path d="M9.3 1.3L13 5L10.5 5C9.8 5 9.3 4.5 9.3 3.8Z" fill="#b3b5c1"/><path d="M5.2 7.6L10.8 7.6M5.2 9.6L10.8 9.6M5.2 11.6L8.6 11.6" fill="none" stroke="#a5a7b3" stroke-width=".9" stroke-linecap="round"/></svg>')
    theme = {'schemaVersion': 1, 'icons': {'file': save('file', page), 'folder': save('folder', folder('blue')), 'folder-open': save('folder-open', folder('blue', True))},
             'fileNames': {}, 'fileExtensions': {}, 'folderNames': {}, 'folderNamesExpanded': {}}
    for name, (color, glyph, exts, names) in FILES.items():
        p = save(name, tile(color, glyph))
        for e in exts.split():
            assert e not in theme['fileExtensions'], e
            theme['fileExtensions'][e] = p
        for n in names.split():
            assert n not in theme['fileNames'], n
            theme['fileNames'][n] = p
    quiet = save('folder-quiet', folder('gray')), save('folder-quiet-open', folder('gray', True))
    groups = [(n, save(f'folder-{m}', folder('blue', False, m)), save(f'folder-{m}-open', folder('blue', True, m))) for m, n in FOLDERS.items()]
    for names, closed, opened in groups + [(QUIET, *quiet)]:
        for n in names.split():
            assert n not in theme['folderNames'], n
            theme['folderNames'][n], theme['folderNamesExpanded'][n] = closed, opened
    with open(os.path.join(ROOT, 'icons.json'), 'w', encoding='utf8', newline=chr(10)) as f:
        f.write(json.dumps(theme, indent=1) + chr(10))
    n = sum(len(theme[k]) for k in ('icons', 'fileNames', 'fileExtensions', 'folderNames', 'folderNamesExpanded'))
    print(len(os.listdir(OUT)), 'svgs,', n, 'mappings (limit 512),', os.path.getsize(os.path.join(ROOT, 'icons.json')), 'bytes (limit 65536)')


if __name__ == '__main__':
    main()
