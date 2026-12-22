#!/bin/sh
set -eu
cd "$(dirname "$0")"
nickel export build.ncl > lecture.json
typst compile main.typ lecture.pdf
typst compile --input notes=yes main.typ instructor.pdf
