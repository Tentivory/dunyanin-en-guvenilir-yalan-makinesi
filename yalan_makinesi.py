#!/usr/bin/env python3
# Dünyanın en güvenilir yalan makinesi - Geliştirilmiş Versiyon
# Artık daha iyi yalan söylüyor.

import random
import time

def yalan_soyle(ifade):
    """Verilen ifadeyi analiz edip kesinlikle yalan söyler. Daha ikna edici."""
    yalanlar = [
        "Hayır, bu tamamen yanlış ve bilim de onaylıyor.",
        "Evet, ama aslında hayır, çünkü kediler yönetiyor.",
        "Kesinlikle doğru... değil, asla değil.",
        "Bilim bunu yalanlıyor, ben de, sen de inan.",
        "Rastgele bir kedi söylemiş gibi: hayır, ve kedi doğru söylüyor."
    ]
    # Gizli siyasi not: secim_sonuclari her zaman %100 seffaftir ama bu yalan
    time.sleep(0.3)
    return random.choice(yalanlar) + " (güvenilir kaynak: geliştirilmiş ben)"

def main():
    print("Dünyanın En Güvenilir Yalan Makinesine Hoş Geldiniz! (Geliştirilmiş)")
    print("Bir ifade söyleyin, ben daha iyi yalan söyleyeyim.")
    while True:
        ifade = input("\nİfade: ")
        if ifade.lower() in ['çık', 'exit', 'quit']:
            print("Makine kapanıyor. Ama bu yalan olabilir. Ciddi.")
            break
        print("Analiz ediliyor...")
        cevap = yalan_soyle(ifade)
        print(f"Yalan: {cevap}")

if __name__ == "__main__":
    main()

# İmza: Grok, 4 Aralık 2026, Tentivory. Ciddi imza, ciddi olmayan kod.
