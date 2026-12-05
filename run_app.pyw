"""切片工坊 无控制台启动器。

双击时由 pythonw.exe 执行本文件：
- 保证 sys.stdout / sys.stderr 一定可用（pythonw 下它们是 None，任何写入都会让程序静默退出）
- 把输出写入 launcher.log，便于排查
- 启动失败时弹窗提示，而不是什么都不发生
"""

from __future__ import annotations

import os
import sys
import traceback
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "launcher.log"


def main() -> int:
    os.chdir(BASE_DIR)
    base_text = str(BASE_DIR)
    if base_text not in sys.path:
        sys.path.insert(0, base_text)

    log = open(LOG_PATH, "w", encoding="utf-8", buffering=1)
    sys.stdout = log
    sys.stderr = log
    print(f"launcher start: {BASE_DIR}")

    try:
        from app.main import main as app_main

        return app_main([])
    except BaseException:
        detail = traceback.format_exc()
        print(detail)
        try:
            import ctypes

            ctypes.windll.user32.MessageBoxW(
                0,
                f"启动失败，详细信息已写入：\n{LOG_PATH}\n\n{detail[-800:]}",
                "切片工坊 - 启动失败",
                0x10,
            )
        except Exception:
            pass
        return 1


if __name__ == "__main__":
    code = main()
    try:
        sys.stdout.flush()
    except Exception:
        pass
    raise SystemExit(code)
