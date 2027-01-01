# Bash Labs website

The full Bash Labs site: Home, Services, Work, Choose us, About and Contact. It is plain HTML, CSS and JavaScript, with nothing to install. Any static host can serve this folder as it is.

## See it on your computer

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## What is where

| Path | What it holds |
| --- | --- |
| `index.html` | Every page. It is generated, so change `source/build.py` instead |
| `site.css` | All styles |
| `site.js` | Page switching, hero cards, services picker, enquiry form |
| `motion.js` | Scroll and opening animation (GSAP, included here) |
| `mascot.js`, `mascot-art.js` | The mascot typing on the laptop |
| `toss.js` | The 3D boxes that move around the pages |
| `chat.js` | The AI chat |
| `img/`, `fonts/` | Pictures and fonts |
| `brand/` | Mascot, its poses and the poster |
| `source/` | The page generator and the Blender scripts behind the 3D pictures |

## Change the words

Edit `source/build.py`, then:

```
pip install pillow
cd source
python build.py
```

Projects, services, team, questions and the reasons to choose us are lists near the top of that file. The chat's knowledge is built from the same lists.

## Before launch

1. **Enquiry form.** It checks what people type but sends nothing yet. Connect it in `site.js`, at "Connect the real enquiry endpoint here".
2. **AI chat.** Without a service behind it, the chat gives short ready-made answers. For real AI replies, run a small server endpoint that receives `{rules, turns}` and returns `{text}`, and set `window.CHAT_URL` to its address before `chat.js` loads. Keep the AI key on the server, never in this repository.

## Make the 3D pictures again

The scripts in `source/` need Python with `bpy` (Blender), Pillow and NumPy. Create `source/renders/` and run them from `source/`, for example:

```
python icons.py phone pin
python ic2.py
python wscenes.py 1 ipacio
python wpost.py
```

`ic2.py` and `wpost.py` expect every picture in their list to be rendered first. `source/records/` keeps one-off scripts for reference; they point to files that are not here.

## Credits

Space Grotesk and Inter (SIL Open Font License), GSAP (GreenSock standard license), tool logos from Simple Icons (CC0) and Lobe Icons (MIT).
