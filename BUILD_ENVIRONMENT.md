# 构建环境与迁移说明

## 当前状态

工程整理包包含 54 个文件，约 14.2 MB 未压缩数据。该包保留核心 P2 生成脚本、参考场景数据、构建底图、审计脚本、记录及当前 P2 地图成品。

## 已确认的绝对路径依赖

以下路径来自原工程脚本，迁移到其他 Windows 电脑前需要配置化：

- 项目根目录：`C:/Users/shen/.zcode/workspace/draft-10722bc8-84da-4bfe-b24c-83205ee8fb99/山河万里行_交接`
- YDWE：`D:/地图编辑/YDWE_1.32.15_En_1.1`
- War3 底图位置：`D:/地图编辑/WAR3/Warcraft III Frozen Throne/Maps/FrozenThrone/(4)CentaurGrove.w3x`

主要涉及：
- `p2/build_p2.py`
- `p2/selfcheck_p2.py`
- `p2/gen_p2_jass.py`
- `p2/gen_p2_obj.py`
- `p2/p2_content.py`
- `p2/audit_runtime.py`
- `p2/render_p2_terrain.py`

## 依赖项

完整构建/自检需要原工程对应版本的：
- YDWE 工具链及 w3x2lni
- pjass
- JASS `common.j`、`blizzard.j`
- w3x2lni 的 `destructable.ini`、`doodad.ini`
- Warcraft III 对应底图资源

上述依赖并未全部包含在整理包中。不能通过伪造依赖文件来宣称编译门禁通过。

## 已完成的离线检查

- `audit_runtime.py`：164 项通过。
- `balance_audit.py`：通过；16 名英雄六个定位组内最大偏差 8.7%，低于 10% 门槛。
- 根目录 P2 成品与 `p2/out` 成品哈希一致。
- 指定地形/地图构建产物与反向解包结果逐字节一致。

## 未完成

- 尚未在独立 Windows 环境完成全量重建。
- `selfcheck_p2.py` 因缺少上述 YDWE/JASS 依赖未完成。
- pjass 门禁未在当前环境复现。
- 未进行游戏内实机测试。

## 下一阶段建议

1. 将所有绝对路径集中到一个配置文件或环境变量。
2. 为构建脚本增加启动前依赖检查，并输出清晰的缺失项。
3. 在保留原始输出的前提下，在独立 Windows/YDWE 环境执行完整构建。
4. 对构建产物执行哈希与反向解包检查。
5. 经明确授权后再进行游戏内测试。
