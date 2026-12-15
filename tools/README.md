# tools · 脚本资产

> 2026-12-14 固化。**这是可复用资产，不要放 `.tmp\`（临时目录会被清）。**
> 脚本均为一次性跑通后沉淀，使用前先读对应流程文档。

## 运行环境
- Python 解释器：`C:\Users\<你>\.workbuddy\binaries\python\versions\3.13.12\python.exe`
- 已装依赖：`numpy` / `pillow`（用 `python -m pip install numpy pillow` 装到该解释器）
- ffmpeg：系统 PATH 可用

## Tela 客户端（核心）
| 脚本 | 用途 |
|---|---|
| `tela_client.py` | **底层**：直连 Tela MCP（读 `~/.workbuddy/mcp.json` 的 tela-studio url+Bearer），提供 `rpc()` / `tool()` / `upload()` |
| `gen_shot1.py` | 生成单张干净首帧图（含 ref 参考图） |
| `gen_video1.py` | 单段图生视频（single 模式） |
| `gen_tela_trans.py` | **首尾帧转场**（fl2va）：前镜末帧 → 后镜首帧，2 秒 |
| `batch_shots.py` | 批量生成镜头 2–6 的首帧图 + 视频，产出 manifest.json |
| `poll.py` / `poll_video.py` / `poll_bgm.py` | 轮询任务状态 |

## 配乐（YuE2 Studio）
| 脚本 | 用途 |
|---|---|
| `gen_bgm.py` | 提交 BGM 生成（`POST /v1/music/jobs`，模板抄库内纯器乐曲目） |

## 剪辑合成
| 脚本 | 用途 |
|---|---|
| `assemble.py` | 6 段统一规格 + 白光/调色 + 拼接（原最终版） |
| `assemble_v2.py` | 带光晕转场（xfade fadewhite）的拼接 |
| `assemble_with_tela.py` | 含 Tela 首尾帧转场的拼接（当前主版本用） |
| `mix_bgm.py` / `mix_bgm_tela.py` | BGM 混音（amix + alimiter） |

## 注意
- `tela_client.py` 依赖本机 `~/.workbuddy/mcp.json` 里的 Tela token，换机需重新配。
- 路径硬编码了本机目录（`C:\tela\`、`D:\画布输入\`、`C:\漫剧工作台\.tmp`），换项目要改。
- 这些是**一次性脚本**，不是通用库；改用途前先看 `成片制作全流程.md` 对应章节。
