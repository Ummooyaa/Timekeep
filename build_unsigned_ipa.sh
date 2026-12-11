#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

APP_NAME=Timekeep

[ -f Config.xcconfig ] || echo 'DEVELOPMENT_TEAM =' > Config.xcconfig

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
[ -d "$APP_PATH" ] || { echo "error: not found $APP_PATH"; exit 1; }

rm -rf build/Payload
mkdir -p build/Payload
cp -R "$APP_PATH" build/Payload/
rm -rf "build/Payload/$APP_NAME.app/_CodeSignature"

(cd build && zip -qry "$APP_NAME-unsigned.ipa" Payload)
echo "Done: build/$APP_NAME-unsigned.ipa"
