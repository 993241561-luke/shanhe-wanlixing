# 构建环境与迁移说明

## 当前状态

工程整理包保留核心 P2 生成脚本、参考场景数据、构建底图、审计脚本、记录及当前 P2 地图成品。路径配置已集中到 `p2/p2_paths.py`，构建、自检与地形预览脚本已接入该配置模块（本次离线工作区版本）。

## 依赖项

完整构建/自检需要原工程对应版本的 YDWE 工具链及 w3x2lni、pjass、JASS `common.j` / `blizzard.j`、w3x2lni 的 `destructable.ini` / `doodad.ini`，以及 Warcraft III 对应底图资源。上述依赖并未全部包含在整理包中，不能通过伪造依赖文件来宣称编译门禁通过。

## 路径配置变量

- `SHANHE_YDWE_ROOT`：YDWE 安装目录。
- `SHANHE_WAR3_ROOT`：Warcraft III 安装目录。
- `SHANHE_BASE_MAP`：底图 W3X 文件路径。
- `SHANHE_OUTPUT_MAP`：构建中间输出地图路径。
- `SHANHE_WORKSPACE_MAP`：构建后复制到工程根目录的地图路径。
- `SHANHE_GAME_MAP`：构建后复制到游戏 Maps 目录的地图路径。
- `SHANHE_VERIFY_DIR`：反向解包验证目录。
- `SHANHE_W3E` / `SHANHE_TERRAIN_PREVIEW`：地形预览输入/输出路径。
- `SHANHE_FONT_REGULAR` / `SHANHE_FONT_BOLD`：预览图中文字体文件。

## 已完成的离线检查（此前交接记录）

- `audit_runtime.py`：164 项通过。
- `balance_audit.py`：通过；16 名英雄六个定位组内最大偏差 8.7%，低于 10% 门槛。
- 根目录 P2 成品与 `p2/out` 成品哈希一致。
- 指定地形/地图构建产物与反向解包结果逐字节一致。

## 本轮检查

- 所有 `p2/*.py` 均通过 Python `py_compile` 语法检查。
- 已将构建输出位置、物编输出位置、自检依赖位置、审计默认目录和地形预览输入/输出改为配置路径。
- 这不是 Windows/YDWE 全量构建验证；尚未在独立 Windows 环境完成全量重建，也未进行游戏内实机测试。

## 下一阶段

1. 增加构建启动前依赖检查，并输出清晰的缺失项。
2. 在 Windows/YDWE 环境执行完整构建，保留原始输出。
3. 对构建产物执行哈希与反向解包检查。
4. 经明确授权后再进行游戏内测试。
