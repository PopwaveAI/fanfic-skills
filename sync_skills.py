#!/usr/bin/env python3
"""Fanfic Skills 同步脚本
将 fanfic-skills/ 下的 SKILL.md 同步到 ~/.workbuddy/skills/
用法:
    python3 sync_skills.py --skills   # 同步所有 skill
"""

import os
import sys
import shutil
import yaml
from pathlib import Path

SKILLS_DIR = Path.home() / ".workbuddy" / "skills"

def load_mapping():
    """加载 skill-mapping.yaml"""
    script_dir = Path(__file__).parent
    mapping_path = script_dir / "skill-mapping.yaml"
    with open(mapping_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def sync_skills():
    """同步所有 skill 到 ~/.workbuddy/skills/"""
    script_dir = Path(__file__).parent
    mapping = load_mapping()
    skills = mapping.get("skills", {})

    SKILLS_DIR.mkdir(parents=True, exist_ok=True)

    synced = 0
    for skill_key, skill_info in skills.items():
        src = script_dir / skill_info["path"]
        dst = SKILLS_DIR / skill_key / "SKILL.md"

        if not src.exists():
            print(f"⚠️  {skill_key}: 源文件不存在 {src}")
            continue

        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"✅ {skill_key} → {dst}")
        synced += 1

    print(f"\n同步完成：{synced}/{len(skills)} 个 skill")

def main():
    if len(sys.argv) < 2:
        print("用法: python3 sync_skills.py --skills")
        sys.exit(1)

    if "--skills" in sys.argv:
        sync_skills()

if __name__ == "__main__":
    main()
