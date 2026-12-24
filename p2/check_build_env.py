# -*- coding: utf-8 -*-
"""构建前只读检查：报告缺失依赖，不启动 War3、不修改工程。"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p2_paths as P

checks = [
    ("YDWE Lua", Path(P.LUA), "SHANHE_YDWE_ROOT"),
    ("w3x2lni 脚本目录", Path(P.W2L), "SHANHE_YDWE_ROOT"),
    ("pjass", Path(P.PJASS), "SHANHE_YDWE_ROOT"),
    ("JASS common.j", Path(P.CJ), "SHANHE_YDWE_ROOT"),
    ("JASS blizzard.j", Path(P.BJ), "SHANHE_YDWE_ROOT"),
    ("底图 W3X", Path(P.SRC_MAP), "SHANHE_BASE_MAP / SHANHE_WAR3_ROOT"),
    ("参考场景资源", Path(P.REF), "工程包中的 _refcheck/xd"),
    ("destructable.ini", Path(P.DESTRUCTABLE_INI), "YDWE w3x2lni 数据目录"),
    ("doodad.ini", Path(P.DOODAD_INI), "YDWE w3x2lni 数据目录"),
    ("物编表 ability.ini", P.P2_DIR.parent / "table" / "ability.ini", "工程包 table/"),
    ("物编表 unit.ini", P.P2_DIR.parent / "table" / "unit.ini", "工程包 table/"),
    ("物编表 item.ini", P.P2_DIR.parent / "table" / "item.ini", "工程包 table/"),
]
missing = []
print("《山河万里行》构建环境预检（只读）")
for label, path, hint in checks:
    ok = path.exists()
    print(("[OK] " if ok else "[缺失] ") + label + "：" + str(path))
    if not ok:
        missing.append((label, hint))
print("\n结果：%d/%d 项存在。" % (len(checks)-len(missing), len(checks)))
if missing:
    print("需要补齐：")
    for label, hint in missing:
        print("- %s：%s" % (label, hint))
    sys.exit(1)
print("预检通过。此结果只代表依赖文件存在，不代表构建或游戏测试通过。")
