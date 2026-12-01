# BoardUI（未随仓库分发）

BoardUI 的 agent 说明没有附开源许可，这里不收录正文。需要时从官方注册表拉到本目录：

```sh
python3 references/upstream/boardui/fetch.py   # 在技能目录下执行
```

脚本从 https://www.boardui.com/r/skill.json 下载，把其中的 SKILL.md 存成 `UPSTREAM.md`、各参考文件存到 `references/`，并打印 SHA-256 以便核对版本。使用条款见 https://www.boardui.com/license 。
