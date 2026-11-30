"""Türkçe Net çıktı stilini SessionStart kancasıyla bağlama verir.

Claude masaüstü uygulaması ve Agent SDK oturumları kendi sistem istemini kullanır; seçili çıktı stili
isteme girmez. Eklenti kancaları da masaüstünde çalışmadığı için bu betik kullanıcı ayarına
(~/.claude/settings.json) SessionStart kancası olarak eklenir; açılışta ve her sıkıştırmadan sonra çalışır.
Terminal CLI stili kendisi yüklediği için orada bir şey yazmaz.

Kanca çıktısı 10.000 karakterde kesildiğinden stil iki parçada verilir: argüman 1 ya da 2.
"""
import os
import re
import sys
from pathlib import Path

if os.environ.get("CLAUDE_CODE_ENTRYPOINT", "cli") == "cli" or os.environ.get("NET_YANIT_KANCA") == "0":
    sys.exit(0)

dosya = Path(__file__).resolve().parent.parent / "output-styles" / "turkce-net.md"
if not dosya.is_file():
    sys.exit(0)

metin = dosya.read_text(encoding="utf-8").replace("\r\n", "\n")
govde = re.sub(r"\A---\n.*?\n---[ \t]*\n", "", metin, count=1, flags=re.S)
bas, ayrac, son = govde.partition("## Biçim seçimi")

if len(sys.argv) > 1 and sys.argv[1] == "2":
    cikti = "# Çıktı stili: Türkçe Net (net-yanit, 2/2)\n\n" + ayrac + son
else:
    cikti = (
        "# Çıktı stili: Türkçe Net (net-yanit, 1/2)\n"
        "Bu oturumun çıktı stili budur. Her yanıtta uy; sıkıştırmadan ve devirden sonra da geçerlidir.\n\n"
        + bas.strip() + "\n"
    )

sys.stdout.buffer.write(cikti.encode("utf-8"))
