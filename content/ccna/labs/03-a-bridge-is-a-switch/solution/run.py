"""Run me: python run.py - builds the lab and reports on it."""
import pathlib

from netlab import ns

if not ns.available():
    raise SystemExit("network namespaces are not available on this machine")

script = pathlib.Path("lab.sh").read_text(encoding="utf-8")
result = ns.run(
    script
    + ns.ISOLATE
    + """
echo "--- bridge ports"
bridge link 2>/dev/null || echo "  (no bridge)"
echo "--- addresses"
ip -br addr
echo "--- pings across the bridge"
for n in 1 2 3; do isolate "h$n" || echo "  (no h$n)"; done
for pair in "1 2" "1 3" "2 3"; do
  set -- $pair
  pid="ns_h$1"
  nsenter -t "${!pid}" -n ping -c1 -i0.2 -w1 "10.0.0.$2" >/dev/null 2>&1 \
    && echo "  h$1 -> h$2 reachable" || echo "  h$1 -> h$2 UNREACHABLE"
done
echo "--- learned MAC addresses"
bridge fdb show br br0 2>/dev/null | grep -v permanent || echo "  (none)"
"""
)
print(result.stdout, end="")
if result.stderr.strip():
    print("--- errors")
    print(result.stderr, end="")
raise SystemExit(0 if result.ok else 1)
