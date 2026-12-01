set dotenv-load

default:
  @just --list

get year="2026" day="1":
  aoc download --input-only --input-file task.txt --year {{year}} --day {{day}}

watch:
  ls *.* | entr -c python3 main.py


