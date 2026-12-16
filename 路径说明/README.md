# 漫剧工作台 · 路径说明

> 更新：2026-12-16 ｜ 实测环境：本机 Windows  
> 一句话：**Tela 把素材吐在 `outputs/`，画布只认自己项目里的 `imports/`，中间必须复制一次。**

---

## 1. Tela 输出路径

**根目录**

```
C:\tela\Tela-H3-Studio-main\outputs\
```

| 子目录         | 内容                | 产物样例                           |
| ----------- | ----------------- | ------------------------------ |
| `images\`   | 文生图 / 图生图（首帧、设定图） | `shot1_star_lake_frame.png`    |
| `videos\`   | 文生视频 / 图生视频（含首尾帧） | `v01_star_lake_grasslight.mp4` |
| `swaps\`    | 换人 / 换脸产物         | —                              |
| `upscales\` | 超分放大产物            | —                              |
| `uploads\`  | 上传过的参考素材          | —                              |
| `cache\`    | 引擎缓存，**不用管**      | —                              |

**要点**

- 每个产物旁边都有一个同名 `.meta.json`（记录 prompt、seed、模型、采样参数、耗时）。
- 分辨率：图片默认 2560×1440（4mp 档），视频默认 1312×736（0.98 档）。
- 文件名由提交时的 `out_name` 决定，不填则自动生成。
- 判断新产物看文件时间，或调 `get_task_status` 拿 `output_rel`。

---

## 2. 画布（AI Canvas）输入路径

**项目根目录**

```
D:\画布输入\
```

**项目文件夹命名格式：`名称-短ID`**

```
D:\画布输入\
├── 11-f065dc0d\
├── 12.13-86d9e588\
├── 四楼-68769607\
├── 夜原星湖-83b1cb87\      ← 作品《夜原星湖》
├── 锣影-817f3a7e\          ← 作品《锣影》
├── 画皮-a4b89bbe\
└── 这个游戏不对劲，我挖矿成神！-6afe6996\
```

**单个项目内部结构**

| 位置              | 用途                             |
| --------------- | ------------------------------ |
| `<项目>\imports\` | **素材入库目录**——图片 / 视频 / 音频都复制到这里 |

**作品 → 画布项目对应表（一部作品 = 一个独立项目）**

| 作品 | 画布项目目录 |
|---|---|
| 夜原星湖 | `D:\画布输入\夜原星湖-83b1cb87\imports\` |
| 锣影 | `D:\画布输入\锣影-817f3a7e\imports\` |

> ⚠️ **铁律：一部作品一个独立画布项目。** 新作品开做时先在画布 `project_create` 建同名项目，素材只进该作品的 `imports\`，**绝不能把新作品的素材放进其他作品的画布项目**（曾犯错：把《锣影》的周婆/沈清参考图误放进《夜原星湖》项目，已被纠正）。



---

## 3. 关键规则（实测踩过的坑）

**❌ 错的做法**：把 Tela 的 `outputs\` 外部路径直接传给画布导入接口  
→ 会被拒绝（该目录未授权给画布）。

**✅ 正确流程**：

```
Tela 输出                复制              画布项目内             建节点
C:\tela\...\outputs\  ──────────→  D:\画布输入\<项目>\imports\  ──────────→  画布 source 节点
   images / videos                    （可用项目内路径）        file_import_media_to_canvas
```

1. 把产物从 Tela 输出目录**复制**到目标项目的 `imports\`（可顺手改名）。
2. 用**项目内路径**（如 `D:\画布输入\夜原星湖-83b1cb87\imports\xxx.mp4`）调用  
   `file_import_media_to_canvas`。
3. 成功后返回 `nodeId`，节点类型为 `source-image` / `source-video`。

> 传 `expectedContext` 信封容易触发 `CONTEXT_REFRESH_REQUIRED`，直接调用更稳。

---

## 4. 实际例子（夜原星湖）

```
生成   C:\tela\Tela-H3-Studio-main\outputs\videos\v01_star_lake_grasslight.mp4
  ↓ 复制并改名
入库   D:\画布输入\夜原星湖-83b1cb87\imports\夜原星湖_成片_40s_最终版.mp4
  ↓ file_import_media_to_canvas（项目内路径）
画布   node-import-8so0qnoof（source-video，status=success）
```

---

## 5. 附：其他工具输出路径

| 工具              | 输出路径                                                            | 说明                                                   |
| --------------- | --------------------------------------------------------------- | ---------------------------------------------------- |
| YuE2 Studio（配乐） | `D:\AImusic\YuE2-Studio-3.6.0-portable-windows-x64\data\media\` | `.flac` + `-cover.jpg`，曲库信息走 `GET /v1/library/songs` |
| 本工作台成片          | `C:\漫剧工作台\*.mp4`                                                | 各版本成片（原版/调色/转场/最终/Tela转场）                            |
| 声墨 Shengmo（配音） | 数据 `D:\声墨\ShengMo\ShengMo\`（`drafts\p-xxx\audio\` 原始句 wav 44.1k、`voices\`、`models\`、`logs\`）；DB `C:\Users\Lenovo\AppData\Local\ShengMo\shengmo.db` | 分句导出：`export_project(dir=工作区\音色试听, per_sentence)` → 48k wav；AIGC 提示音设置 `aigcBeepOff` 只能界面改（已关） |

---

## 6. 常用工具速查

| 用途              | 地址 / 命令                                                   | 说明                                                     |
| --------------- | --------------------------------------------------------- | ------------------------------------------------------ |
| Tela Studio（Web/API） | `http://127.0.0.1:17860` | 更新：`/api/update/status`、`POST /api/update/prepare {"mirror":"https://gh-proxy.com/"}`、`POST /api/update/restart`；升级后需查 `/api/mcp/status`，若 `enabled=false` 用 `POST /api/mcp/config {"enabled":true}` 重开 MCP（17890）；进度 `/api/task`；引擎在 `bin/`（tela.exe 0.5.22），更新用 `tela-windows-x86_64-cu134.zip`（SHA-256 校验，旧版备份 `C://tela//_engine_update//backup_v0.5.20//`） |
| Tela MCP 服务     | `http://127.0.0.1:17890/mcp`                              | Bearer token 在 `~/.workbuddy/mcp.json` 的 `tela-studio` |
| Tela 生成         | MCP 调 `submit_image` / `submit_video` / `get_task_status` | 产物落 `C:\tela\...\outputs\`                             |
| YuE2 Studio（配乐） | `http://127.0.0.1:8791/v1/...`                            | 生成 `POST /v1/music/jobs`，曲库 `GET /v1/library/songs`    |
| 画布项目列表          | `D:\画布输入\` 下按目录名                                          | 格式 `名称-短ID`                                            |
| 声墨 Shengmo（配音） | 本地 MCP（端口 11456） | 声音**统一用声墨**：design_voice → 试听确认 → **逐句设情绪 set_sentence(emotion=…)** → generate → export_project |


> Tela 与 YuE2 是两个不同的服务，端口别混：**Tela = 17890（MCP），YuE2 = 8791（HTTP API）**。

## 8. Tela「外部音轨驱动」防坑（2026-12-16）

- 要让 Tela 用指定音轨（声墨配音）生成：**多参参考只放参考图**（不要把 wav 放进参考音频），音频只放 `audio_mode=custom_file` + `audio_file=<wav>`（界面：音频轨模式「上传外部音轨驱动」）；提示词用 I2VA 三段、**不要写 `<Audio 1>`、不要用 `<d>` 重念台词**。
- 该模式 MCP `submit_video` 不支持，需走 Studio 本地 API：`POST http://127.0.0.1:17860/api/generate/video`。
- 反向教训：`ref_items` 放 wav + `<Audio 1>` 只是音色参考、会触发模型自生音频（corr 0.02–0.31）；`dub` 子模式=AI 重配音，不是贴外部音轨。
- 先用 5s / mp 0.5 短测（约 2 分钟）验证「输出音轨 vs 输入 wav 相关系数 ≈1.0」再跑长镜。详见 `成片制作全流程.md` §14。
