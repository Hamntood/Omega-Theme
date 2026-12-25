"""Builds Omega Theme: app themes, terminal palettes and orca-plugin.json.
usage: python tools/build.py"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = '1.0.0'
REPO = 'https://github.com/Hamntood/Omega-Theme'


def w(p, o):
    p = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    s = json.dumps(o, indent=2, ensure_ascii=False) + chr(10)
    with open(p, 'w', encoding='utf8', newline=chr(10)) as f:
        f.write(s)
    return len(s.encode())


def a(rgb, alpha):
    return f'rgb({rgb} / {alpha})'


WHITE, BLACK, BLUE, BLUE_L = '255 255 255', '0 0 0', '10 132 255', '0 122 255'

DARK = {
    # canvas and raised materials: cool graphite, each step a little lighter
    'background': '#111217', 'editor-surface': '#131419', 'foreground': '#f5f5f7',
    'card': '#202125', 'card-foreground': '#f5f5f7',
    'popover': '#27282d', 'popover-foreground': '#f5f5f7',
    'primary': '#0071e3', 'primary-foreground': '#ffffff',
    'secondary': '#2f3037', 'secondary-foreground': '#f5f5f7',
    'muted': '#2a2b31', 'muted-foreground': '#a8a8b1',
    'accent': '#30313a', 'accent-foreground': '#ffffff',
    # glass edges: thin white light instead of grey lines
    'border': a(WHITE, .10), 'floating-border': a(WHITE, .17), 'menu-separator': a(WHITE, .09),
    'input': a(WHITE, .15), 'ring': '#0a84ff',
    'chart-1': '#0a84ff', 'chart-2': '#30d158', 'chart-3': '#ff9f0a', 'chart-4': '#bf5af2', 'chart-5': '#ff375f',
    # one continuous frame around the glass
    'sidebar': '#1b1c20', 'sidebar-foreground': '#f5f5f7',
    'sidebar-primary': '#0071e3', 'sidebar-primary-foreground': '#ffffff',
    'sidebar-accent': '#2b2c33', 'sidebar-accent-foreground': '#ffffff',
    'sidebar-border': a(WHITE, .12), 'sidebar-ring': '#0a84ff',
    'worktree-sidebar': '#1b1c20', 'worktree-sidebar-foreground': '#f5f5f7',
    'worktree-sidebar-accent': '#26272d', 'worktree-sidebar-accent-foreground': '#ffffff',
    'worktree-sidebar-border': a(WHITE, .10), 'worktree-sidebar-section-divider': a(WHITE, .08),
    'worktree-sidebar-ring': '#0a84ff',
    'worktree-sidebar-active': a(BLUE, .22), 'worktree-sidebar-active-border': a(BLUE, .38),
    'host-badge': a(WHITE, .09), 'host-badge-foreground': '#c7c7cf',
    'tab-bar': '#1b1c20', 'tab-active': a(WHITE, .13), 'tab-active-foreground': '#ffffff',
    'tab-inactive-foreground': '#a6a6af',
    'split-divider': a(WHITE, .09), 'split-divider-hover': '#0a84ff',
    # chat: blue glass bubble, recessed code, no grey boxes
    'chat-user-message': a(BLUE, .32), 'chat-bold-foreground': '#ffffff', 'chat-muted-foreground': '#a6a6af',
    'chat-inline-code': a(WHITE, .08), 'chat-inline-code-foreground': '#e9e9f0', 'chat-inline-code-border': a(WHITE, .10),
    'chat-code-block': a(BLACK, .30), 'chat-selection': a(BLUE, .42), 'chat-selection-foreground': '#ffffff',
    'text-link': '#62b2ff', 'editor-selection': a(BLUE, .32),
    'diff-added': '#30d158', 'diff-removed': '#ff5e57',
    'git-decoration-added': '#4cd970', 'git-decoration-modified': '#ffb84d', 'git-decoration-deleted': '#ff6961',
    'git-decoration-renamed': '#64d2ff', 'git-decoration-untracked': '#5fdca8', 'git-decoration-copied': '#da8fff',
    'git-decoration-ignored': '#7a7a83',
}
LIGHT = {
    'background': '#ffffff', 'editor-surface': '#ffffff', 'foreground': '#1d1d1f',
    'card': '#ffffff', 'card-foreground': '#1d1d1f',
    'popover': '#ffffff', 'popover-foreground': '#1d1d1f',
    'primary': '#0071e3', 'primary-foreground': '#ffffff',
    'secondary': '#e9e9ef', 'secondary-foreground': '#1d1d1f',
    'muted': '#f3f3f7', 'muted-foreground': '#63636b',
    'accent': '#e8e9f0', 'accent-foreground': '#1d1d1f',
    'border': a(BLACK, .11), 'floating-border': a(BLACK, .13), 'menu-separator': a(BLACK, .09),
    'input': a(BLACK, .17), 'ring': '#0071e3',
    'chart-1': '#007aff', 'chart-2': '#34c759', 'chart-3': '#ff9500', 'chart-4': '#af52de', 'chart-5': '#ff2d55',
    'sidebar': '#f1f2f7', 'sidebar-foreground': '#1d1d1f',
    'sidebar-primary': '#0071e3', 'sidebar-primary-foreground': '#ffffff',
    'sidebar-accent': '#e3e4ec', 'sidebar-accent-foreground': '#1d1d1f',
    'sidebar-border': a(BLACK, .10), 'sidebar-ring': '#0071e3',
    'worktree-sidebar': '#f1f2f7', 'worktree-sidebar-foreground': '#1d1d1f',
    'worktree-sidebar-accent': '#e6e7ee', 'worktree-sidebar-accent-foreground': '#1d1d1f',
    'worktree-sidebar-border': a(BLACK, .10), 'worktree-sidebar-section-divider': a(BLACK, .09),
    'worktree-sidebar-ring': '#0071e3',
    'worktree-sidebar-active': a(BLUE_L, .14), 'worktree-sidebar-active-border': a(BLUE_L, .30),
    'host-badge': a(BLACK, .06), 'host-badge-foreground': '#55555d',
    'tab-bar': '#f1f2f7', 'tab-active': '#ffffff', 'tab-active-foreground': '#1d1d1f',
    'tab-inactive-foreground': '#63636b',
    'split-divider': a(BLACK, .10), 'split-divider-hover': '#0071e3',
    'chat-user-message': a(BLUE_L, .13), 'chat-bold-foreground': '#000000', 'chat-muted-foreground': '#63636b',
    'chat-inline-code': a(BLACK, .055), 'chat-inline-code-foreground': '#1d1d1f', 'chat-inline-code-border': a(BLACK, .08),
    'chat-code-block': a('235 238 247', .72), 'chat-selection': a(BLUE_L, .24), 'chat-selection-foreground': '#000000',
    'text-link': '#0066cc', 'editor-selection': a(BLUE_L, .20),
    'diff-added': '#1f7a35', 'diff-removed': '#c9252d',
    'git-decoration-added': '#1f7a35', 'git-decoration-modified': '#a05a00', 'git-decoration-deleted': '#c9252d',
    'git-decoration-renamed': '#0071a4', 'git-decoration-untracked': '#0f766e', 'git-decoration-copied': '#8944ab',
    'git-decoration-ignored': '#85858d',
}

# code colors by role: (scopes, dark, light, font style)
CODE = [
    (['comment', 'punctuation.definition.comment'], '#8b95a1', '#5d6c79', 'italic'),
    (['keyword', 'storage', 'storage.type'], '#ff7ab2', '#9b2393', None),
    (['string', 'string.regexp'], '#ff8a80', '#c41a16', None),
    (['constant.character.escape'], '#ffa14f', '#a04800', None),
    (['constant', 'constant.numeric', 'constant.language', 'variable.language'], '#d9c97c', '#1c00cf', None),
    (['entity.name.function', 'support.function'], '#67d4bf', '#23656f', None),
    (['entity.name.type', 'support.class', 'support.type'], '#dabaff', '#3900a0', None),
    (['entity.name.tag'], '#ff7ab2', '#9b2393', None),
    (['entity.other.attribute-name', 'support.type.property-name', 'meta.property-name'], '#8fc8ff', '#0a5c9e', None),
    (['variable.parameter'], '#e6e6eb', '#3c3c43', None),
    (['markup.heading'], '#ffffff', '#000000', 'bold'),
    (['markup.underline.link'], '#62b2ff', '#0066cc', 'underline'),
    (['markup.inserted'], '#4cd970', '#1f7a35', None),
    (['markup.deleted', 'invalid'], '#ff6961', '#c9252d', None),
]

TERM_KEYS = ('background foreground cursor cursorAccent selectionBackground selectionForeground bold '
             'black red green yellow blue magenta cyan white '
             'brightBlack brightRed brightGreen brightYellow brightBlue brightMagenta brightCyan brightWhite').split()
TERM = {
    'dark': ('#111216 #f5f5f7 #0a84ff #ffffff #2b5a94 #ffffff #ffffff '
             '#3a3b42 #ff6961 #30d158 #ffd60a #58a6ff #cc85f8 #4fcbe0 #d5d5db '
             '#a6a6af #ff8780 #63e6a0 #ffe566 #85c1ff #dda6ff #7fdcff #ffffff').split(),
    'light': ('#ffffff #1d1d1f #0071e3 #ffffff #b9d8fb #000000 #000000 '
              '#1d1d1f #c9252d #1f7a35 #9a5200 #0066cc #8944ab #006b8f #7c7c84 '
              '#63636b #b01a22 #1a6e2e #8a4700 #0050b8 #9c2f86 #005c75 #63636b').split(),
}

# Orca's Use button applies the first theme of each base, so the glass pair leads. Ids are permanent once published.
VARIANTS = [
    ('omega-dark-aurora', 'Omega Dark Aurora', 'dark', 'images/aurora-dark.jpg'),
    ('omega-light-aurora', 'Omega Light Aurora', 'light', 'images/aurora-light.jpg'),
    ('omega-dark', 'Omega Dark', 'dark', None),
    ('omega-light', 'Omega Light', 'light', None),
]
SHOTS = [
    ('images/shot-chat-dark.jpg', 'An agent chat and the file tree in Orca with the Omega Dark Aurora theme', 'Omega Dark Aurora'),
    ('images/shot-chat-light.jpg', 'An agent chat and the file tree in Orca with the Omega Light Aurora theme', 'Omega Light Aurora'),
    ('images/shot-terminal-dark.jpg', 'A terminal in Orca with a test run and a Git diff in the Omega Dark palette', 'Omega Dark terminal colors'),
    ('images/shot-terminal-light.jpg', 'A terminal in Orca with a test run and a Git diff in the Omega Light palette', 'Omega Light terminal colors'),
]


def theme(base, image=None):
    dark = base == 'dark'
    t = {'schemaVersion': 1, 'base': base,
         'tokens': {'--' + k: v for k, v in (DARK if dark else LIGHT).items()}}
    if image:
        t['background'] = {'path': image, 'opacity': 1, 'size': 'cover', 'position': 'center'}
    t['tokenColors'] = [
        {'scope': s if len(s) > 1 else s[0],
         'settings': {'foreground': d if dark else l, **({'fontStyle': f} if f else {})}}
        for s, d, l, f in CODE]
    return t


def main():
    for i, _, base, img in VARIANTS:
        print(i, w(f'themes/{i}.json', theme(base, img)), 'bytes')
    for b in ('dark', 'light'):
        w(f'terminal/omega-{b}.json', {'schemaVersion': 1, 'mode': b, 'terminal': dict(zip(TERM_KEYS, TERM[b], strict=True))})
    w('orca-plugin.json', {
        '$schema': 'https://raw.githubusercontent.com/stablyai/orca/main/docs/schemas/plugins/orca-plugin.v2.schema.json',
        'manifestVersion': 2, 'id': 'omega-theme', 'name': 'Omega Theme', 'version': VERSION,
        'description': 'Glass themes for Orca, dark and light: folded blue light behind your terminals and chats, '
                       'with matching terminal colors and file icons.',
        'author': {'name': 'Hamntood', 'url': 'https://github.com/Hamntood'}, 'repository': REPO, 'license': 'MIT',
        'engines': {'orca': '>=1.4.253'}, 'execution': 'data',
        'icon': 'images/icon.png',
        'cover': {'path': 'images/cover.jpg', 'alt': 'Two Orca windows, Omega Dark Aurora in front of Omega Light Aurora, over folded blue light'},
        'screenshots': [{'path': p, 'alt': a, 'caption': c} for p, a, c in SHOTS],
        'contributes': {
            'themes': [{'id': i, 'title': t, 'path': f'themes/{i}.json'} for i, t, _, _ in VARIANTS],
            'terminalThemes': [{'id': f'omega-{b}', 'title': f'Omega {b.title()}', 'path': f'terminal/omega-{b}.json'}
                               for b in ('dark', 'light')],
            'iconThemes': [{'id': 'omega-files', 'title': 'Omega Files', 'path': 'icons.json'}],
        },
    })


if __name__ == '__main__':
    main()
