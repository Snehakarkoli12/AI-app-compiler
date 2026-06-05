import networkx as nx
from core.ir.schemas import UnifiedApplicationIR

class CompilerDependencyAnalyzer:
    @staticmethod
    def build_graph(ir: UnifiedApplicationIR) -> nx.DiGraph:
        G = nx.DiGraph()

        # 1. Map Data Schema Tables Nodes
        for table_name, fields in ir.database.tables.items():
            G.add_node(f"db:{table_name}", type="database", data=fields)
            for field in fields:
                if field.references:
                    target_table = field.references.split(".")[0]
                    G.add_edge(f"db:{table_name}", f"db:{target_table}", relation="foreign_key")

        # 2. Map Service Layer API Endpoint Nodes
        for endpoint in ir.api.endpoints:
            api_node_id = f"api:{endpoint.method}:{endpoint.path}"
            G.add_node(api_node_id, type="api", data=endpoint)
            if endpoint.response_body_ref in ir.database.tables:
                G.add_edge(api_node_id, f"db:{endpoint.response_body_ref}", relation="resolves_to")

        # 3. Map View Component UI Nodes
        for comp_id, component in ir.ui.components.items():
            ui_node_id = f"ui:{comp_id}"
            G.add_node(ui_node_id, type="ui", data=component)
            api_target_id = f"api:{component.binds_to_api}"
            
            # Connect the nodes. If the api node wasn't registered above, it initializes empty, catching the error
            if api_target_id not in G:
                G.add_node(api_target_id)
            G.add_edge(ui_node_id, api_target_id, relation="fetches_from")

        return G