#!/bin/zsh
set -e
clang++ -O3 -std=c++17 -fobjc-arc -Wno-deprecated-declarations -framework Cocoa -framework Metal -framework MetalKit -framework CoreVideo -framework AVFoundation -framework CoreMedia -framework QuartzCore src/Main.mm -o build/Walk
