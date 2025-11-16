#!/usr/bin/env bash
# Run tests locally and generate HTML report
pytest -n auto --html=report.html --self-contained-html -q
echo "Report generated: report.html"
