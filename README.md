# Fabric Retail Demo

Démo Microsoft Fabric pour le secteur **Retail multi-sites** avec flux clients.

## Scénario métier

Réseau de boutiques **PitStop** (convenience) et **Regional Select** (premium) situées sur des aires de services autoroutières.

## Architecture Fabric

```
┌─────────────────────────────────────────────────────────────────────────┐
│                       Workspace: WS_Retail_Demo                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐             │
│  │  CSV Files   │────▶│   Pipeline   │────▶│  Lakehouse   │             │
│  │  (raw data)  │     │  PL_Ingest   │     │  LH_Sales    │             │
│  └──────────────┘     └──────────────┘     └──────┬───────┘             │
│                                                    │                     │
│  ┌──────────────┐     ┌──────────────┐            │                     │
│  │   Simulator  │────▶│ Eventstream  │────▶┌──────▼───────┐             │
│  │   (Python)   │     │ ES_Sales_RT  │     │ KQL Database │             │
│  └──────────────┘     └──────────────┘     │ KDB_Sales_RT │             │
│                                             └──────┬───────┘             │
│                                                    │                     │
│  ┌──────────────┐     ┌──────────────┐     ┌──────▼───────┐             │
│  │    Agent     │◀───▶│   Semantic   │◀────│   Report     │             │
│  │  Assistant   │     │    Model     │     │  Dashboard   │             │
│  └──────────────┘     └──────────────┘     └──────────────┘             │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Structure du repo

```
├── data/raw/               # Données CSV
│   ├── dim_stores.csv      # Boutiques
│   ├── dim_products.csv    # Produits
│   └── fact_sales.csv      # Transactions
├── notebooks/              # Notebooks Fabric
├── scripts/                # Générateurs Python
├── kql/                    # Requêtes KQL
├── agent/                  # Config Agent
└── docs/                   # Documentation
```

## Naming convention

| Type | Préfixe | Exemple |
|------|---------|---------|
| Workspace | WS_ | WS_Retail_Demo |
| Lakehouse | LH_ | LH_Sales |
| Pipeline | PL_ | PL_Ingest_Sales |
| Dataflow | DF_ | DF_Transform |
| Eventstream | ES_ | ES_Sales_RT |
| KQL Database | KDB_ | KDB_Sales_RT |
| Semantic Model | SM_ | SM_Sales |
| Report | RPT_ | RPT_Dashboard |
| Agent | AGT_ | AGT_SalesAssistant |

## Déploiement

```bash
# 1. Générer les données
python scripts/generate_data.py

# 2. Dans Fabric
# - Créer workspace WS_Retail_Demo
# - Créer Lakehouse LH_Sales
# - Upload data/raw/*.csv dans Files/raw/
# - Exécuter notebook 01_setup_lakehouse
```

## Prérequis

- Capacité Fabric F64+
- Python 3.10+
