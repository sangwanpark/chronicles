#!/bin/sh
# 전체 다시 만들기: sh source/build.sh
set -e
cd "$(dirname "$0")/hist" && python3 merge2.py
cd ../hub && python3 build.py
cd .. && python3 pack.py
echo "완료: 저장소 맨 위의 index.html 과 다섯 폴더를 갱신했습니다."
