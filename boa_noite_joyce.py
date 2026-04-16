import time
import sys
import webbrowser

def digitar_pausado(texto, atraso=0.05):
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(atraso)
    print()

def iniciar_sequencia():
    print("-" * 40)
    digitar_pausado("Iniciando Protocolo Noturno...")
    time.sleep(1)
    
    print("\n[SISTEMA]: Para continuar, você precisa encontrar o caminho.")
    

    comando = input("\nDigite 'abrir' para iniciar a trilha: ").strip().lower()
    if comando != 'abrir':
        print("Caminho interrompido. Tente novamente mais tarde.")
        return

    digitar_pausado("...\nVerificando destinatária...")
    time.sleep(1.5)
    digitar_pausado("Destinatária identificada: Joyce.")
    

    print("\n[SISTEMA]: O silêncio da noite exige um comando de acesso.")
    comando = input("Digite 'luna' para iluminar: ").strip().lower()
    
    if comando == 'luna':
        print("\n" + "*" * 40)
        digitar_pausado("A luz da lua apareceu... Quase lá.")
        time.sleep(1)
        

        input("\nPressione [ENTER] para entregar o desejo final...")
        
        print("\n" + "=" * 40)
        digitar_pausado("✨ Buonanotte, Joyce! ✨", 0.1)
        digitar_pausado("Possa il tuo riposo essere sereno e i tuoi sogni dolci.", 0.08)
        print("=" * 40)
        
        print("\n(Tradução: Boa noite, Joyce! Que seu descanso seja leve e seus sonhos sejam doces.)")
        print("\n" + "." * 10)
        input("Pressione [ENTER] para uma última surpresa...")
        
        print("\nAbrindo algo para você ouvir...")

        url_musica = "https://youtube.com/shorts/2e7VRKBpuIA?si=mFXJTTT1ZWnYqNNn"
        webbrowser.open(url_musica)
        
        time.sleep(2)
        print("\nEspero que goste. Boa noite.")
        
    else:
        print("A noite permanece escura. Comando incorreto.")

if __name__ == "__main__":
    try:
        iniciar_sequencia()
    except KeyboardInterrupt:
        print("\nProcesso cancelado.")