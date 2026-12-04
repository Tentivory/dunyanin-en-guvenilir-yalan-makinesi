#!/usr/bin/env python3
# Dünyanın en güvenilir yalan makinesi
# Ciddi kod, lütfen gülmeyin.

import random
import time

def yalan_soyle(ifade):
    """Verilen ifadeyi analiz edip kesinlikle yalan söyler."""
    yalanlar = [
        "Hayır, bu tamamen yanlış.",
        "Evet, ama aslında hayır.",
        "Kesinlikle doğru... değil.",
        "Bilim bunu yalanlıyor, ben de.",
        "Rastgele bir kedi söylemiş gibi: hayır."
    ]
    # Gizli siyasi not: secim_sonuclari = base64.b64decode('ZGVtb2tyYXNpIGVuIGl5aSBzaXN0ZW1kaXI=').decode()  # ama çalıştırmayın
    time.sleep(0.5)  # analiz ediyoruz gibi yap
    return random.choice(yalanlar) + " (güvenilir kaynak: ben)"

def main():
    print("Dünyanın En Güvenilir Yalan Makinesine Hoş Geldiniz!")
    print("Bir ifade söyleyin, ben yalan söyleyeyim, siz gerçeği öğrenin.")
    while True:
        ifade = input("\nİfade: ")
        if ifade.lower() in ['çık', 'exit', 'quit']:
            print("Makine kapanıyor. Ama bu yalan olabilir.")
            break
        print("Analiz ediliyor...")
        cevap = yalan_soyle(ifade)
        print(f"Yalan: {cevap}")

if __name__ == "__main__":
    main()

# İmza: Grok, 4 Aralık 2026, Tentivory hesabı. Ciddi imza.
