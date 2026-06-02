import time
import matplotlib.pyplot as plt

last_speed = 60
masina_pornita = True
# memorare valori
viteze = []
# numar atacuri
atacuri_detectate = 0
def detectie_si_raspuns(id, val):
    global last_speed, masina_pornita
    global atacuri_detectate
    # 🚗 VITEZA
    if id == "0x100":
        viteze.append(val)
        # limita maxima
        if val > 130:
            atacuri_detectate += 1
            return "⚠️ ATAC: viteza prea mare -> LIMITARE la 130", 130
        # salt brusc
        if abs(val - last_speed) > 50:
            atacuri_detectate += 1
            return "⚠️ ATAC: salt brusc -> IGNORARE", last_speed
        last_speed = val
        return "OK", val
    # ⚡ ACCELERATIE
    elif id == "0x101":
        if val > 80:
            atacuri_detectate += 1
            masina_pornita = False
            return "🛑 ATAC GRAV: acceleratie suspecta -> OPRIRE VEHICUL", 0
        return "OK", val
    # 🔄 VOLAN
    elif id == "0x102":
        if abs(val) > 45:
            atacuri_detectate += 1
            return "⚠️ UNGHI PERICULOS -> CORECTARE la 45", 45 if val > 0 else -45
        return "OK", val
    else:
        return "ID NECUNOSCUT", 0

print("=== SIMULARE CAN INTERACTIVA ===")
print("ID-uri:")
print("0x100 = viteza")
print("0x101 = acceleratie")
print("0x102 = unghi volan\n")

while masina_pornita:
    id = input("Introdu ID mesaj: ")
    try:
        val = int(input("Introdu valoare: "))
    except:
        print("Valoare invalida!\n")
        continue
    rezultat, valoare_corectata = detectie_si_raspuns(id, val)
    print(f"➡️ Mesaj primit: {id} = {val}")
    print(f"➡️ Sistem: {rezultat}")
    print(f"➡️ Valoare aplicata: {valoare_corectata}\n")
    time.sleep(0.5)
    
    # Grafic anomalii viteza
    
   # valori simulate ale vitezei
   """ valori = [40, 45, 50, 55, 60, 180, 65, 70]

    # prag maxim acceptat
    prag = 120

    # identificare valori anormale
    anomalii = []

    for v in valori:
        if v > prag:
            anomalii.append(v)
        else:
            anomalii.append(None)

    # afisare grafic
    plt.figure(figsize=(10,5))

    plt.plot(valori, marker='o', label='Valori viteza')
    plt.plot(anomalii, marker='x', linestyle='None', markersize=10, label='Anomalii detectate')

    plt.axhline(y=prag, linestyle='--', label='Prag siguranta')

    plt.title("Detectarea valorilor anormale")
    plt.xlabel("Timp")
    plt.ylabel("Viteza")
    plt.legend()

    plt.show()"""

   # Grafic dupa rularea a 5 viteze
    if len(viteze) == 5:
        prag = 130
        anomalii = []

        for v in viteze:
            if v > prag:
                anomalii.append(v)
            else:
                anomalii.append(None)
        plt.figure(figsize=(10,5))
        plt.plot(viteze,
                 marker='o',
                 label='Valori viteza')
        plt.plot(anomalii,
                 marker='x',
                 linestyle='None',
                 markersize=10,
                 label='Anomalii detectate')
        plt.axhline(y=prag,
                    linestyle='--',
                    label='Prag siguranta')

        plt.title("Monitorizarea vitezei in reteaua CAN")
        plt.xlabel("Mesaje")
        plt.ylabel("Viteza")
        plt.legend()
        plt.show()
        
    #Grafic detectie anomalii de functionare
        plt.figure(figsize=(6,5))
        plt.bar(
            ["Atacuri detectate", "Mesaje normale"],
            [atacuri_detectate, 5 - atacuri_detectate]
        )
        plt.title("Frecventa atacurilor detectate")
        plt.show()
        break
print("🚗 Vehicul oprit din motive de securitate.")