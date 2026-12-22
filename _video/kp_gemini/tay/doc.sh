for i in "$@"; do echo "=== $i"; sed -n '1p;3p' /home/claude/kp/hoc/$i.txt | sed 's/🧰 Công cụ liên quan.*Nguồn số liệu/ Nguồn số liệu/' | cut -c1-9500; done
