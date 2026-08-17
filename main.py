from colectores.sys_colector import SysColector
from colectores.net_colector import NetColector
from audit import Audit
import uuid
import datetime
import pprint

def main():
    print("Iniciando Auditoria")
    scope = ["System","Network"]
    current_audit = Audit()
    current_audit.start()
    current_audit.audit["identity"]["uuid"] = str(uuid.uuid4())
    current_audit.audit["identity"]["data"] = datetime.datetime.now(
    datetime.timezone.utc
).isoformat()
    current_audit.get_perfil(scope)
    # Instanciar o coletor corretamente
    syscoletor = SysColector()
    netcolector = NetColector()
    
    # Coletar informações
    sysresumo = syscoletor.coletar_sys_info(current_audit)
    netresumo = netcolector.coletar_network_info(current_audit)
    
    # Ou usar o método conveniente:
    # resumo = coletor.coletar_tudo()
    for scope_item in scope:
        current_audit.audit["scope"].append(str(scope_item))
    print("Fim da auditoria")
    UUID = current_audit.audit["identity"]["uuid"]
    print(f"Informações Auditoria: {UUID}")
    

    pprint.pprint(current_audit.audit, indent=4)
    

if __name__ == "__main__":
    main()