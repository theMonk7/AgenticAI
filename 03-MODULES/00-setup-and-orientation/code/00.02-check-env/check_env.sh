#!/usr/bin/env bash
# Prints required tool versions and where they resolve. Exit code 1 if a required tool is missing.
set -u

required=(git uv python3)
optional=(gh docker ollama code)
missing=0

check() {
  local tool=$1 kind=$2
  if path=$(command -v "$tool" 2>/dev/null); then
    version=$("$tool" --version 2>/dev/null | head -n 1)
    printf "  ok   %-8s %-40s %s\n" "$tool" "$path" "$version"
  else
    printf "  %-4s %-8s not found\n" "$( [ "$kind" = req ] && echo FAIL || echo skip )" "$tool"
    [ "$kind" = req ] && missing=1
  fi
}

echo "Required:"; for t in "${required[@]}"; do check "$t" req; done
echo "Optional:"; for t in "${optional[@]}"; do check "$t" opt; done

echo "PATH order (first match wins):"
echo "$PATH" | tr ':' '\n' | nl | head -n 12

exit $missing
