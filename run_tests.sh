#!/bin/sh
pip install --quiet flask pytest
python3 -m pytest /project/app/test_app.py -v
