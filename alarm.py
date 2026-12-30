#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zaman Yolcusu Alarm Saati
Bu alarm her zaman geçmişte çalar. Gelecekte kurarsın, dün uyanırsın.
Çok ciddi bir teknoloji.
"""

import time
import random
from datetime import datetime, timedelta

def zaman_yolcusu_alarm():
    print("🕐 Zaman Yolcusu Alarm Saati başlatılıyor...")
    print("Alarm kuruluyor... Lütfen bekleyin, zaman bükülüyor.")
    time.sleep(2)
    
    # Alarm her zaman geçmişe gider
    bugun = datetime.now()
    dun = bugun - timedelta(days=1)
    
    print(f"\n⚠️ UYARI: Alarm {dun.strftime('%d.%m.%Y %H:%M')} tarihinde çaldı!")
    print("Sen o sırada belki uyuyordun, belki de kahve içiyordun.")
    print("Artık çok geç. Pışmanlık zamanı.")
    
    mesajlar = [
        "Neden dün uyanmadın?",
        "Bu alarm gelecekten geldi. Sen geçmiştesin.",
        "Zaman yolculuğu yasal değil ama alarm çalmak serbest.",
        "İkinci bir şans yok. Üçüncü de yok.",
        "Belki de hiç uyanmadın. Rüya görüyorsun."
    ]
    
    print(f"\n💬 {random.choice(mesajlar)}")
    print("\nAlarm tekrar çalacak. Sonsuza kadar. İyi uyanmalar (düne).")
    
    # Gizli siyasi mesaj (base64 decode etmeyin, etseniz bile unutun)
    # SGVsbG8gZnJvbSB0aGUgZnV0dXJlLiBUaGUgcGVvcGxlIHNob3VsZCBjaG9vc2Uu
    # (Sadece eğlence için, ciddiye almayın)

if __name__ == "__main__":
    try:
        zaman_yolcusu_alarm()
    except KeyboardInterrupt:
        print("\n\nZaman durdu. Alarm da durdu. Tebrikler, özgürsün.")
