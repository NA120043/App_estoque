import socket

ESP_IP = "10.0.0.109"  # Substituir pelo IP real
PORTA = 12345
texto = str
def enviar_mensagem(mensagem):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((ESP_IP, PORTA))
            s.sendall(f"{mensagem}\n".encode())
        print("Mensagem enviada com sucesso!")
        print(mensagem)
    except Exception as e:
        print(f"Erro: {e}")

#if __name__ == "__main__":
    #while texto != "F":
        #texto = input("Digite a mensagem para enviar: ")
        #enviar_mensagem(texto)