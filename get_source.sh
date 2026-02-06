#!/bin/bash
set -e

VERSION="0.7.0"
ARCHIVE="yaml-cpp-${VERSION}.tar.gz"
URL="https://github.com/jbeder/yaml-cpp/archive/refs/tags/yaml-cpp-${VERSION}.tar.gz"

mkdir -p source
cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "📥 Downloading yaml-cpp ${VERSION}"
    curl -L -o "$ARCHIVE" "$URL"
fi

rm -rf yaml_cpp-${VERSION}
tar -xzf "$ARCHIVE"

# ✅ 디렉토리명 리네임
mv yaml-cpp-yaml-cpp-${VERSION} yaml-cpp-${VERSION}

echo "✅ yaml-cpp source ready"

