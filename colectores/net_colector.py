import subprocess
import pprint


class NetColector():
    
    def coletar_network_info(self,audit):
            pprint.pprint("Iniciando coleta de informação: Network")
            try:
                net_system = subprocess.run(["ip", "addr", "show"], capture_output=True, text=True)
                conectivity = subprocess.run(["ping", "-c", "3", "8.8.8.8"], capture_output=True, text=True)
                audit._atualizar_perfil("net_info",{
                    "network": net_system.stdout,
                    "conectivity": conectivity.stdout
                })
                
            except Exception as e:
                print(f"Erro ao coletar informações de rede: {e}")
                audit.perfil["net_info"] = {"erro": str(e)}
            
            

    