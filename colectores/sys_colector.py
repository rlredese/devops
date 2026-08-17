import subprocess
import pprint



class SysColector():
    
    def coletar_sys_info(self, audit):
        pprint.pprint("Iniciando coleta de informação: System")
        try:
            os_system = subprocess.run(["uname", "-a"], capture_output=True, text=True)
            hostname = subprocess.run(["hostname"], capture_output=True, text=True)
            audit._atualizar_perfil("sys_info",{
                "os_system": os_system.stdout.strip(),
                "hostname": hostname.stdout.strip()
            })
            
        except Exception as e:
            print(f"Erro ao coletar informações do sistema: {e}")
            audit.perfil["sys_info"] = {"erro": str(e)}
        
        
