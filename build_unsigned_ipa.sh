#!/bin/bash
# Timekeep：编译未签名 IPA（需在 macOS + Xcode 15+ 上运行）
# 用法：把本脚本放进 Timekeep-1.0.1/ 目录，然后执行 ./build_unsigned_ipa.sh
set -euo pipefail
cd "$(dirname "$0")"

APP_NAME=Timekeep

# 工程引用了 Config.xcconfig，但源码里只有 .example，缺了会编译失败
[ -f Config.xcconfig ] || echo 'DEVELOPMENT_TEAM =' > Config.xcconfig

[ -f translate.py ] && python3 translate.py Sources

rm -rf build
xcodebuild \
  -project "$APP_NAME.xcodeproj" \
  -target "$APP_NAME" \
  -configuration Release \
  -sdk iphoneos \
  SYMROOT="$PWD/build" \
  CODE_SIGNING_ALLOWED=NO \
  CODE_SIGNING_REQUIRED=NO \
  CODE_SIGN_IDENTITY="" \
  DEVELOPMENT_TEAM="" \
  build

APP_PATH="build/Release-iphoneos/$APP_NAME.app"
[ -d "$APP_PATH" ] || { echo "error: 找不到 $APP_PATH"; exit 1; }

rm -rf build/Payload
mkdir -p build/Payload
cp -R "$APP_PATH" build/Payload/
rm -rf "build/Payload/$APP_NAME.app/_CodeSignature"

(cd build && zip -qry "$APP_NAME-unsigned.ipa" Payload)
echo "✓ 完成：build/$APP_NAME-unsigned.ipa"
