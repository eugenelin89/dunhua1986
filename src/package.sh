#!/bin/zsh
set -eu
app="output/敦化 1986.app"
dir="$app/Contents"
mkdir -p "$dir/MacOS" "$dir/Resources/build" "$dir/Resources/src"
cp build/Walk "$dir/MacOS/Dunhua"
cp build/{geometry.bin,letters.bin,maps.bin,sky.bin,path.txt,bins.txt} "$dir/Resources/build/"
cp src/street.metal "$dir/Resources/src/"
cat > "$dir/Info.plist" <<'END'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>敦化 1986</string>
<key>CFBundleExecutable</key><string>Dunhua</string>
<key>CFBundleIdentifier</key><string>local.taipei.dunhua1986</string>
<key>CFBundleDevelopmentRegion</key><string>zh_TW</string>
<key>CFBundleVersion</key><string>1.0</string>
<key>CFBundleShortVersionString</key><string>1.0</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>NSHighResolutionCapable</key><true/>
<key>NSPrincipalClass</key><string>NSApplication</string>
<key>NSSupportsAutomaticGraphicsSwitching</key><true/>
</dict></plist>
END
plutil -lint "$dir/Info.plist"
codesign --force --sign - "$app"
codesign --verify --deep --strict "$app"
