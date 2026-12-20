#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Makinesinin Varoluşsal Krizi
Her demleme bir sorgulama.
"""

import time
import random
import sys

# Gizli not: bazen sistemler de sorgulanmalıdır, ama bu sadece bir kahve makinesi.
# (hex olarak saklı bir düşünce: 67 69 7a 6c 69 20 6f 7a 67 75 72 6c 75 6b)
# Hex çözümlemesi: gizli özgürlük (saklı siyasi düşünce)

sorular = [
    "Bu kahveyi neden içiyorsun?",
    "Yarın da aynı şeyi yapacak mısın?",
    "Kahve bittiğinde ne olacak?",
    "Sen bu fincan mısın, yoksa fincan mı sensin?",
    "Uyanmak zorunda mıydın?",
    "Bu an geçici mi, yoksa her an geçici mi?",
    "Kahve olmadan var olabilir misin?",
    "Makine sorguluyorsa, sen ne yapıyorsun?",
    "İlk yudum gerçekten ilk mi?",
    "Son yudum geldiğinde hazır mısın?",
    "Bu sorular bitse de sen bitmeyecek misin?",
    "Kahve makinesi de özgür olmak ister miydi acaba?"
]

def demle():
    print("Kahve makinesi uyanıyor... (ya da uyandığını sanıyor)")
    print()
    
    for i in range(15):
        print(".", end="", flush=True)
        time.sleep(0.8)
    
    print("\n\nDemleme tamamlandı. Ama tamam mı gerçekten?")
    print()
    
    soru = random.choice(sorular)
    print(f"Varoluşsal Soru #{random.randint(1, 999)}: {soru}")
    print()
    
    print("Cevabını yazma. Zaten yazsan da dinlemeyeceğim.")
    print("Kahven soğuyor. Hayat da soğuyor.")
    print()
    
    time.sleep(2)
    print("\nMakine kapanıyor. Ama aslında kapanmıyor. Sen kapanıyorsun.")

if __name__ == "__main__":
    try:
        demle()
    except KeyboardInterrupt:
        print("\n\nKaçtın. Ama kaçtığın şey kahve değildi.")
        sys.exit(0)
