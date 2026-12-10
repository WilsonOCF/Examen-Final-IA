# -*- coding: utf-8 -*-
"""Regenera todos los entregables desde content.py: python scripts/build_all.py"""
import os, runpy
here = os.path.dirname(os.path.abspath(__file__))
for s in ("build_docx.py", "build_pptx.py", "build_landing.py"):
    print(">>", s); runpy.run_path(os.path.join(here, s), run_name="__main__")
