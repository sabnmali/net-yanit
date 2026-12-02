"""Türkçe Net biçimini her kullanıcı mesajında tek satırla hatırlatır (UserPromptSubmit kancası).

Stilin tamamı yalnız oturum açılışında gelir; uzun sohbette model başlıksız düz metne kayıyordu.
Satır kısa tutulur, çünkü her turda bağlama eklenir. NET_YANIT_KANCA=0 kapatır.
"""
import os
import sys

if os.environ.get("NET_YANIT_KANCA") == "0":
    sys.exit(0)

sys.stdout.buffer.write(
    "Yanıt biçimi Türkçe Net: turu bitiren her yanıt `### <emoji> <Ad>` arşiv başlığıyla başlar, "
    "kısa cevapta tek başlık yeter; sohbete verilen iş bittiyse 🏁 Kapanış (arşivle, açık tut ya da sil).\n".encode("utf-8")
)
