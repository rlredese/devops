from model.scopes import Scopes
import json
class Audit:
    perfil = {}
    audit = {}
    def start(self):
        self.audit = {
            "identity": {
                "uuid": None,
                "data":None
                },
            "scope": [],
            "evidences": [],
            "findings": []
        }
    def _atualizar_perfil(self,chave,valor):
          evidence = {chave:valor}
          self.audit["evidences"].append(str(evidence))
    def get_perfil(self,scope):
        current_scope = Scopes
        self.perfil = current_scope.set_scopes(current_scope,scope)
    def _atualizar_evidencia(self, chave, valor):
            """Método auxiliar para atualizar o perfil de forma consistente"""
            
            self.audit[chave] = valor
        
    def get_perfil_json(self):
            """Retorna o perfil como JSON"""
            return json.dumps(self.perfil, indent=2)
