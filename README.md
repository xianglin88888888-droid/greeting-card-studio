# Greeting Card Studio

用一个 Codex Skill 制作三种离线电子贺卡。每张卡都是独立的 HTML，插画使用内嵌 SVG，无需服务器、外部字体或 JavaScript。

[中文制作教程](skills/greeting-card-studio/references/cards.md) · [圣诞](examples/winter.html) · [生日](examples/birthday.html) · [感谢](examples/thanks.html)

下载示例后用浏览器打开。点击「展信」或使用键盘展开祝福。

## 在项目中使用

将整个 skills/greeting-card-studio 复制到目标项目的 .agents/skills/ 下，开启新的 Codex 会话，输入以下请求。

> 用 $greeting-card-studio 为阿宁制作一张生日卡，署名小满。教我把蛋糕上的蜡烛改成四支。

## Run without Codex

Use Python 3.9+ from the repository root. No third-party dependencies are required. Choose a new output filename each time.

```sh
python skills/greeting-card-studio/scripts/card.py thanks note.html --title "Thank you" --to "Robin" --message "You made my first day easier." --sender "Lee"
python -B test_cards.py
```

## 参与维护

提交问题时附上主题、浏览器版本和可复现步骤，用虚构姓名替换私人信息。修改模板后重新生成对应示例，运行测试，并检查窄屏换行和键盘操作。提交新主题时请同时提供原创插画、教程和示例。

MIT License
