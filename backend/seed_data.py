"""
Seed data for Bruce Assistente - Trillia Product Portfolio
"""

SAMPLE_PRODUCTS = [
    {
        "name": "Analytics Suite",
        "bu": "Data & Analytics",
        "markets": ["Financeiro", "Varejo", "Indústria"],
        "horizons": ["H1", "H2"],
        "brief_description": "Plataforma completa de analytics com dashboards em tempo real, relatórios customizáveis e insights acionáveis para decisões estratégicas.",
        "market_segments": ["Médias Empresas", "Grandes Empresas", "Enterprise"],
        "responsible": "Ana Rodrigues",
        "responsible_email": "ana.rodrigues@trillia.com.br",
        "problem_solved": "Empresas perdem tempo consolidando dados de múltiplas fontes manualmente, gerando relatórios desatualizados e decisões baseadas em informações imprecisas.",
        "use_cases": [
            "Monitoramento de KPIs financeiros em tempo real",
            "Análise de performance de vendas por região e produto",
            "Detecção de anomalias em processos operacionais",
            "Relatórios executivos automatizados para board"
        ],
        "solutions": [
            {"name": "Analytics Starter", "summary": "Dashboards pré-configurados com até 5 fontes de dados integradas. Ideal para empresas iniciando jornada analítica."},
            {"name": "Analytics Pro", "summary": "Plataforma completa com integração ilimitada de dados, IA para previsões e alertas automáticos."},
            {"name": "Analytics Enterprise", "summary": "Solução customizada com data lake próprio, modelos de ML dedicados e SLA garantido."}
        ],
        "doc_links": [
            {"label": "Documentação Técnica", "url": "https://docs.trillia.com/analytics-suite"},
            {"label": "Deck Comercial", "url": "https://drive.trillia.com/decks/analytics-suite"},
            {"label": "Cases de Sucesso", "url": "https://trillia.com/cases/analytics"}
        ],
        "tags": ["analytics", "dados", "dashboard", "BI", "relatórios"]
    },
    {
        "name": "Engage CRM",
        "bu": "Customer Experience",
        "markets": ["Varejo", "Serviços", "Saúde"],
        "horizons": ["H1"],
        "brief_description": "CRM inteligente com automação de jornadas, scoring de leads e integração nativa com canais digitais para maximizar conversão.",
        "market_segments": ["Pequenas Empresas", "Médias Empresas", "Grandes Empresas"],
        "responsible": "Carlos Mendes",
        "responsible_email": "carlos.mendes@trillia.com.br",
        "problem_solved": "Times comerciais perdem oportunidades por falta de visibilidade do pipeline, follow-up manual ineficiente e dificuldade em priorizar leads com maior potencial de fechamento.",
        "use_cases": [
            "Automação de follow-up com leads qualificados",
            "Scoring automático de oportunidades por probabilidade de fechamento",
            "Gestão de pipeline com alertas de estagnação",
            "Integração com WhatsApp, e-mail e telefone"
        ],
        "solutions": [
            {"name": "Engage Basic", "summary": "CRM essencial com pipeline, contatos e tarefas. Até 3 usuários e 1.000 contatos."},
            {"name": "Engage Growth", "summary": "CRM completo com automação de jornadas, integração WhatsApp e scoring de leads."},
            {"name": "Engage Scale", "summary": "CRM enterprise com IA preditiva, múltiplos pipelines e customização avançada."}
        ],
        "doc_links": [
            {"label": "Documentação Técnica", "url": "https://docs.trillia.com/engage-crm"},
            {"label": "Deck Comercial", "url": "https://drive.trillia.com/decks/engage-crm"},
            {"label": "Demo Online", "url": "https://demo.trillia.com/engage"}
        ],
        "tags": ["CRM", "vendas", "leads", "automação", "pipeline"]
    },
    {
        "name": "DataBridge",
        "bu": "Data & Analytics",
        "markets": ["Financeiro", "Indústria", "Logística"],
        "horizons": ["H1", "H2", "H3"],
        "brief_description": "Plataforma de integração de dados que conecta sistemas legados, ERPs e APIs modernas com pipelines automatizados e transformação de dados em tempo real.",
        "market_segments": ["Médias Empresas", "Grandes Empresas", "Enterprise"],
        "responsible": "Fernanda Lima",
        "responsible_email": "fernanda.lima@trillia.com.br",
        "problem_solved": "Sistemas isolados geram silos de informação, retrabalho manual de integração e risco de inconsistência nos dados que alimentam decisões críticas do negócio.",
        "use_cases": [
            "Integração ERP com plataformas de e-commerce",
            "Migração de dados legados para cloud",
            "ETL automatizado para data warehouse",
            "Sincronização de dados entre filiais em tempo real"
        ],
        "solutions": [
            {"name": "DataBridge Connect", "summary": "Integração point-to-point com conectores pré-built para os principais ERPs e CRMs do mercado."},
            {"name": "DataBridge Flow", "summary": "Plataforma de ETL visual com pipelines automatizados e monitoramento de qualidade de dados."},
            {"name": "DataBridge Enterprise", "summary": "Hub de integração completo com orquestração de APIs, governança de dados e streaming em tempo real."}
        ],
        "doc_links": [
            {"label": "Documentação de API", "url": "https://docs.trillia.com/databridge/api"},
            {"label": "Conectores Disponíveis", "url": "https://docs.trillia.com/databridge/connectors"},
            {"label": "Deck Comercial", "url": "https://drive.trillia.com/decks/databridge"}
        ],
        "tags": ["integração", "ETL", "dados", "API", "pipeline", "ERP"]
    },
    {
        "name": "Shield Security",
        "bu": "Cybersecurity",
        "markets": ["Financeiro", "Saúde", "Governo"],
        "horizons": ["H1", "H2"],
        "brief_description": "Solução de segurança cibernética com monitoramento contínuo, detecção de ameaças por IA e resposta automatizada a incidentes para proteção de ativos críticos.",
        "market_segments": ["Médias Empresas", "Grandes Empresas", "Enterprise", "Setor Público"],
        "responsible": "Roberto Alves",
        "responsible_email": "roberto.alves@trillia.com.br",
        "problem_solved": "Empresas ficam expostas a ataques cibernéticos crescentes sem visibilidade em tempo real das ameaças, sem capacidade de resposta rápida e sem conformidade com regulações como LGPD e ISO 27001.",
        "use_cases": [
            "Monitoramento 24/7 de infraestrutura crítica",
            "Detecção e resposta automática a ransomware",
            "Conformidade contínua com LGPD e ISO 27001",
            "Análise de vulnerabilidades em aplicações web"
        ],
        "solutions": [
            {"name": "Shield Monitor", "summary": "SOC-as-a-Service com monitoramento 24/7, alertas em tempo real e relatórios de conformidade mensais."},
            {"name": "Shield Protect", "summary": "Proteção ativa com EDR, firewall gerenciado e resposta automática a incidentes."},
            {"name": "Shield Complete", "summary": "Solução end-to-end com SIEM, threat intelligence, pentest periódico e gestão de vulnerabilidades."}
        ],
        "doc_links": [
            {"label": "Documentação de Segurança", "url": "https://docs.trillia.com/shield"},
            {"label": "Relatório de Compliance", "url": "https://drive.trillia.com/compliance/shield"},
            {"label": "Deck Executivo", "url": "https://drive.trillia.com/decks/shield-security"}
        ],
        "tags": ["segurança", "cybersecurity", "LGPD", "SOC", "proteção", "compliance"]
    },
    {
        "name": "FlowOps",
        "bu": "Automação & Processos",
        "markets": ["Varejo", "Serviços", "Indústria", "Logística"],
        "horizons": ["H2", "H3"],
        "brief_description": "Plataforma de automação de processos com low-code/no-code para digitalizar fluxos operacionais, eliminar tarefas manuais e integrar sistemas sem código.",
        "market_segments": ["Pequenas Empresas", "Médias Empresas", "Grandes Empresas"],
        "responsible": "Juliana Santos",
        "responsible_email": "juliana.santos@trillia.com.br",
        "problem_solved": "Processos manuais e repetitivos consomem tempo do time, geram erros humanos e impedem a escalabilidade do negócio sem contratação proporcional de pessoal.",
        "use_cases": [
            "Automação de aprovação de pedidos e documentos",
            "Onboarding digital de clientes e funcionários",
            "Integração de sistemas sem desenvolvimento customizado",
            "Notificações automáticas em eventos de negócio"
        ],
        "solutions": [
            {"name": "FlowOps Builder", "summary": "Editor visual low-code para criar fluxos automatizados com conectores para +200 aplicações."},
            {"name": "FlowOps Business", "summary": "Automação avançada com RPA, OCR inteligente e gestão de processos BPMN."},
            {"name": "FlowOps AI", "summary": "Automação cognitiva com IA generativa para interpretar documentos, extrair dados e tomar decisões."}
        ],
        "doc_links": [
            {"label": "Documentação da Plataforma", "url": "https://docs.trillia.com/flowops"},
            {"label": "Templates de Processos", "url": "https://docs.trillia.com/flowops/templates"},
            {"label": "Deck Comercial", "url": "https://drive.trillia.com/decks/flowops"}
        ],
        "tags": ["automação", "low-code", "RPA", "processos", "digitalização", "BPM"]
    },
    {
        "name": "CloudScale",
        "bu": "Cloud & Infraestrutura",
        "markets": ["Financeiro", "Varejo", "Saúde", "Indústria"],
        "horizons": ["H1", "H2"],
        "brief_description": "Managed cloud services com migração, otimização de custos e gestão de infraestrutura multi-cloud para empresas que querem escalar com segurança e controle de gastos.",
        "market_segments": ["Médias Empresas", "Grandes Empresas", "Enterprise"],
        "responsible": "Marcos Oliveira",
        "responsible_email": "marcos.oliveira@trillia.com.br",
        "problem_solved": "Empresas migram para cloud sem planejamento adequado, gerando overspending, problemas de segurança e performance instável por falta de expertise em gestão de infraestrutura cloud.",
        "use_cases": [
            "Migração de workloads on-premise para AWS/Azure/GCP",
            "Otimização de custos cloud com rightsizing automático",
            "Gestão de ambientes multi-cloud com painel unificado",
            "FinOps com alertas de gastos e chargeback por departamento"
        ],
        "solutions": [
            {"name": "CloudScale Migrate", "summary": "Assessment, planejamento e execução de migração cloud com zero downtime e rollback garantido."},
            {"name": "CloudScale Manage", "summary": "Gestão contínua de infraestrutura cloud com monitoramento, segurança e otimização de custos."},
            {"name": "CloudScale FinOps", "summary": "Controle financeiro de gastos cloud com dashboards de custo, reservas e savings plans automatizados."}
        ],
        "doc_links": [
            {"label": "Documentação Técnica", "url": "https://docs.trillia.com/cloudscale"},
            {"label": "Calculadora de ROI", "url": "https://trillia.com/roi/cloudscale"},
            {"label": "Deck Comercial", "url": "https://drive.trillia.com/decks/cloudscale"}
        ],
        "tags": ["cloud", "infraestrutura", "migração", "FinOps", "AWS", "Azure", "GCP"]
    }
]
