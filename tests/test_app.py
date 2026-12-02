from pathlib import Path
import sys

project_root = str(Path(__file__).resolve().parents[1])
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.app import build_app


if __name__ == "__main__":
    build_app().queue().launch(share=False, inbrowser=True)
