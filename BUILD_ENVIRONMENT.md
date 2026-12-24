# 构建环境与迁移说明

## 当前状态

工程整理包保留核心 P2 生成脚本、参考场景数据、构建底图、审计脚本、记录及当前 P2 地图成品。构建路径集中在 `p2/p2_paths.py`。

## 路径配置变量

- `SHANHE_YDWE_ROOT`：YDWE 安装目录。
- `SHANHE_WAR3_ROOT`：Warcraft III 安装目录。
- `SHANHE_BASE_MAP`：底图 W3X；默认使用工程内 `base/(4)CentaurGrove.w3x`。
- `SHANHE_OUTPUT_MAP`：构建中间输出地图。
- `SHANHE_WORKSPACE_MAP`：工程根目录地图副本。
- `SHANHE_GAME_MAP`：游戏 Maps 目录地图副本。
- `SHANHE_VERIFY_DIR`：反向解包验证目录。
- `SHANHE_DESTRUCTABLE_INI` / `SHANHE_DOODAD_INI`：可覆盖的物件数据表；默认使用工程参考资源中的副本。
- `SHANHE_FONT_REGULAR` / `SHANHE_FONT_BOLD`：地形预览字体。

## 已完成的离线检查（交接记录）

- `audit_runtime.py`：164 项通过。
- `balance_audit.py`：通过；16 名英雄六个定位组内最大偏差 8.7%，低于 10% 门槛。
- 根目录 P2 成品与 `p2/out` 成品哈希一致。
- 指定地形/地图构建产物与反向解包结果逐字节一致。

## 本轮预检结果

- 工程内底图、参考场景六类资源、三份物编表及参考 destructable/doodad 表均存在。
- 当前执行环境缺少 YDWE Lua、w3x2lni、pjass 和 JASS `common.j` / `blizzard.j`，因此完整构建无法在此环境执行。
- Python 脚本语法检查通过；不代表 JASS 编译或游戏内运行通过。

## 下一阶段

1. 在 Windows/YDWE 环境执行构建环境预检。
2. 补齐对应版本工具链后执行完整构建，保留原始输出。
3. 对构建产物执行哈希与反向解包检查。
4. 经明确授权后再进行游戏内测试。
