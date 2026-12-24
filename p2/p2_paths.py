# -*- coding: utf-8 -*-
"""集中管理《山河万里行》构建环境路径；可用环境变量覆盖默认值。"""
import os
from pathlib import Path

P2_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = P2_DIR.parent
YDWE_ROOT = Path(os.environ.get("SHANHE_YDWE_ROOT", r"D:/地图编辑/YDWE_1.32.15_En_1.1"))
WAR3_ROOT = Path(os.environ.get("SHANHE_WAR3_ROOT", r"D:/地图编辑/WAR3/Warcraft III Frozen Throne"))
LUA = str(YDWE_ROOT / "bin" / "lua.exe")
W2L = str(YDWE_ROOT / "plugin" / "w3x2lni" / "script")
PJASS = str(YDWE_ROOT / "compiler" / "pjass" / "pjass-latest.exe")
CJ = str(YDWE_ROOT / "compiler" / "jass" / "24" / "common.j")
BJ = str(YDWE_ROOT / "compiler" / "jass" / "24" / "blizzard.j")
SRC_MAP = os.environ.get("SHANHE_BASE_MAP", str(PROJECT_ROOT / "base" / "(4)CentaurGrove.w3x"))
REF = str(PROJECT_ROOT / "_refcheck" / "xd")
OUTPUT_MAP = os.environ.get("SHANHE_OUTPUT_MAP", str(PROJECT_ROOT / "release" / "山河万里行_P2.w3x"))
WORKSPACE_MAP = os.environ.get("SHANHE_WORKSPACE_MAP", str(PROJECT_ROOT / "山河万里行_P2.w3x"))
GAME_MAP = os.environ.get("SHANHE_GAME_MAP", str(WAR3_ROOT / "Maps" / "山河万里行_P2.w3x"))
VERIFY_DIR = os.environ.get("SHANHE_VERIFY_DIR", str(P2_DIR / "out" / "verify"))
DESTRUCTABLE_INI = os.environ.get("SHANHE_DESTRUCTABLE_INI", str(PROJECT_ROOT / "_refcheck" / "xd" / "table" / "destructable.ini"))
DOODAD_INI = os.environ.get("SHANHE_DOODAD_INI", str(PROJECT_ROOT / "_refcheck" / "xd" / "table" / "doodad.ini"))
FONT_REGULAR = os.environ.get("SHANHE_FONT_REGULAR", r"C:/Windows/Fonts/msyh.ttc")
FONT_BOLD = os.environ.get("SHANHE_FONT_BOLD", r"C:/Windows/Fonts/msyhbd.ttc")
