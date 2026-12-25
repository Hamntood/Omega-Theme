<p align="center"><img src="images/icon.png" width="112" alt="Omega Theme icon: a glass omega over folded blue light"></p>
<h1 align="center">Omega Theme</h1>
<p align="center">Glass themes for <a href="https://github.com/stablyai/orca">Orca</a>, dark and light.</p>
<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

![Two Orca windows, Omega Dark Aurora in front of Omega Light Aurora, over folded blue light](images/cover.jpg)

Folded blue light sits behind your terminals and agent chats, while the rest of the window stays solid and quiet. One plugin brings the app colors, the terminal colors and the file icons.

## What's inside

| Part | Name | Look |
| --- | --- | --- |
| App theme | **Omega Dark Aurora** | Graphite glass over deep blue light |
| App theme | **Omega Light Aurora** | White glass over a pale version of the same light |
| App theme | **Omega Dark** and **Omega Light** | The same colors without a background picture |
| Terminal colors | **Omega Dark** and **Omega Light** | One 16-color palette for each mode |
| File icons | **Omega Files** | 64 icons for files and folders |

## Install

You need Orca 1.4.253 or later.

1. In Orca, open **Settings → Plugins → Add plugin → From a Git URL…**
2. Paste `https://github.com/Hamntood/Omega-Theme` and press **Install**.
3. On the plugin's page, press **Use**. That applies the dark and light themes, the terminal colors and the icons together.

This command does the same as steps 1 and 2:

```sh
orca plugin install Hamntood/Omega-Theme
```

To choose each part yourself, go to **Settings → Appearance**.

## Turn on the glass

Orca keeps terminals and chats opaque until you lower one setting:

1. Open **Settings → Appearance → Terminal themes → Advanced → Window**.
2. Set **Background opacity** to `0.8`.

On Windows, also turn on **Transparency effects** in **Settings → Personalization → Colors**. While it is off, Orca hides the picture and shows solid colors.

At `0.8`, main text keeps a contrast above 9:1, even over the most difficult part of the picture. Lower values reveal more light and make small gray text harder to read.

## Screenshots

| Dark | Light |
| --- | --- |
| ![Agent chat and file tree in Omega Dark Aurora](images/shot-chat-dark.jpg) | ![Agent chat and file tree in Omega Light Aurora](images/shot-chat-light.jpg) |
| ![Git log, diff and test run in the Omega Dark terminal colors](images/shot-terminal-dark.jpg) | ![Git log, diff and test run in the Omega Light terminal colors](images/shot-terminal-light.jpg) |

The project and the chat in these pictures are samples.

## Main colors

| | Dark | Light |
| --- | --- | --- |
| Background | `#111217` | `#ffffff` |
| Sidebars and tabs | `#1b1c20` | `#f1f2f7` |
| Text | `#f5f5f7` | `#1d1d1f` |
| Accent | `#0071e3` | `#0071e3` |
| Links | `#62b2ff` | `#0066cc` |
| Added | `#30d158` | `#1f7a35` |
| Removed | `#ff5e57` | `#c9252d` |

## Good to know

- The glass appears in terminals and agent chats. Orca keeps the sidebars and the code editor solid.
- If you use **Window material → Acrylic blur** on Windows, choose **Omega Dark** or **Omega Light**. A background picture covers the blur.
- Tested on Windows 11 with Orca 1.4.322. It has not been tested on macOS or Linux yet.

## Change it

The colors, icons and pictures are generated with Python. Edit a script, run it, then check the result:

```sh
python tools/build.py     # app colors, terminal colors and orca-plugin.json
python tools/icons.py     # file icons
python tools/aurora.py    # background pictures (needs numpy, scipy and Pillow)
orca plugin validate .
```

`tools/icon.svg` is the source of the plugin icon.

## License

[MIT](LICENSE). Omega Theme is an independent project. It is not made or endorsed by Orca or by any company whose file types appear in the icons.
