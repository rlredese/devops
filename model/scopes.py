class Scopes:
    def set_scopes(self,scopes):
        audit_scope = {}
        meta_scope = {
            "Network": "net_info",
            "System": "sys_info"

        }
        for scope in scopes:
            if scope in meta_scope:
                audit_scope[scope] = meta_scope[scope]
        print(audit_scope)
        return audit_scope

