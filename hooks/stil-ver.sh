#!/bin/sh
# Masaüstü uygulaması ve Agent SDK oturumları kendi sistem istemini kullanır; seçili çıktı stili
# isteme girmez. Stil bu yüzden oturum başında ve her sıkıştırmadan sonra bağlam olarak verilir.
# Terminal CLI stili kendisi yüklediği için orada çalışmaz.
# Kanca çıktısı 10.000 karakterde kesildiği için stil iki parçada verilir: $1 = 1 ya da 2.

[ "${CLAUDE_CODE_ENTRYPOINT:-cli}" = "cli" ] && exit 0
[ "${NET_YANIT_KANCA:-1}" = "0" ] && exit 0

dosya="$(dirname "$0")/../output-styles/turkce-net.md"
[ -f "$dosya" ] || exit 0

if [ "$1" = "1" ]; then
  printf '%s\n%s\n\n' \
    "# Çıktı stili: Türkçe Net (net-yanit eklentisi, 1/2)" \
    "Bu oturumun çıktı stili budur. Her yanıtta uy; sıkıştırmadan ve devirden sonra da geçerlidir."
  awk 'n>=2 && /^## Biçim seçimi/{exit} n>=2{print} /^---[[:space:]]*$/{n++}' "$dosya"
else
  printf '%s\n\n' "# Çıktı stili: Türkçe Net (net-yanit eklentisi, 2/2)"
  awk '/^## Biçim seçimi/{p=1} p{print}' "$dosya"
fi
