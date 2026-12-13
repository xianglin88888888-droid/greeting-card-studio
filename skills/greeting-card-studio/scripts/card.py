"""Build a standalone, keyboard-friendly greeting card."""
import argparse
from html import escape
from pathlib import Path

themes = {
    "winter": ("圣诞快乐", "愿今夜的灯火，照亮你回家的路。", "#103b37", "#fff3d4", "#e7b967",
               '<path d="M150 26 80 114H111L55 187H245L189 114H220Z"/><circle cx="150" cy="16" r="9"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x,y in [(47,59),(245,40),(68,135),(261,147),(96,28)])),
    "birthday": ("生日快乐", "新的一岁，愿你常有惊喜，也有睡到自然醒的周末。", "#ffdfcd", "#60203d", "#bc394d",
                 '<rect x="55" y="106" width="190" height="82" rx="14"/>'
                 + "".join(f'<rect x="{x-5}" y="57" width="10" height="43"/><path d="M{x} 15q-24 34 0 34q24 0 0-34"/>' for x in (100,150,200))
                 + '<path d="M55 143q19 26 38 0t38 0t38 0t38 0t38 0" fill="none" stroke="#ffdfcd" stroke-width="7"/>'),
    "thanks": ("谢谢你", "谢谢你愿意停下来，听我把话说完。", "#f7f1df", "#244639", "#b74726",
               '<path d="M150 90V195M150 180Q90 179 82 132Q140 132 150 180M150 160Q201 157 218 115Q164 115 150 160" stroke="#244639" fill="#244639"/>'
               + "".join(f'<ellipse cx="150" cy="43" rx="17" ry="33" transform="rotate({a} 150 73)"/>' for a in range(0,360,45))
               + '<circle cx="150" cy="73" r="18" fill="#ffce69"/>')
}


def render(theme, title="", to="", message="", sender=""):
    heading, note, bg, ink, accent, art = themes[theme]
    title, to, message, sender = map(escape, (title or heading, to, message or note, sender))
    return f"""<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:{bg};color:{ink};display:grid;
place-items:center;min-height:100vh;padding:5vw;font:18px/1.8 Georgia,serif}}
main{{text-align:center;width:min(90vw,520px);border:1px solid {accent};
padding:clamp(22px,6vw,55px);overflow-wrap:anywhere}}
svg{{width:80%;max-width:290px}}h1{{font-size:clamp(32px,7vw,52px);line-height:1.3}}
summary{{cursor:pointer;text-decoration:underline;text-underline-offset:6px}}
p,footer{{white-space:pre-wrap}}footer{{font-style:italic}}
@media print{{summary{{display:none}}body{{color:black}}}}
</style><main><svg viewBox="0 0 300 210" fill="{accent}" aria-hidden="true">{art}</svg>
<p>{to}</p><h1>{title}</h1><details><summary>展信 · Open</summary>
<p>{message}</p><footer>{sender}</footer></details></main></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", choices=themes)
    parser.add_argument("output", type=Path)
    for field in ("title", "to", "message", "sender"):
        parser.add_argument("--" + field, default="")
    args = vars(parser.parse_args())
    output = args.pop("output")
    with output.open("x", encoding="utf-8") as file:
        file.write(render(**args))
