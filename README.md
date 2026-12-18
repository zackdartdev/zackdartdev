[![Zack · Integração de sistemas e IA local](profile/header.svg)](https://zacklab.vercel.app)

# Isaac Lamego Silva

Analista de integração de sistemas e fundador da [ZackLab](https://zacklab.vercel.app). Trabalho com APIs, ERPs e IA local.

[Portfólio](https://analystzack-dev.vercel.app) · [Projetos da ZackLab](https://github.com/zackdartdev/zacklab-site) · [Contato](mailto:contato.zacklab@gmail.com)

## Quando uma integração terminou?

Enviei uma página para traduzir. O servidor respondeu com sucesso e me devolveu um identificador. Posso mostrar a tradução?

Ainda não. No **Zenith**, esse identificador só diz que o servidor aceitou o trabalho. O cliente Kotlin guarda o ID, consulta o andamento e aumenta o intervalo entre consultas até encontrar o resultado ou atingir o limite de espera. Se a rede cair depois do envio, repetir o upload pode criar outro trabalho.

É a pergunta que levo para um projeto de ERP também. Quando alguém diz que uma nota foi integrada, quero saber se ela chegou à fila, se passou pelas regras fiscais ou se o lançamento já aparece na controladoria. Cada resposta muda o que o sistema precisa registrar e o que o suporte deve conferir.

## Projetos e decisões de engenharia

| Projeto | Problema que resolvi | O que dá para consultar |
| --- | --- | --- |
| **Shu Island** · Electron, TypeScript, Node.js | Como dar ferramentas a um modelo local sem entregar a decisão a ele? O cliente MCP apresenta a chamada para confirmação. As integrações com Google Calendar, Tasks, Drive e Notion usam OAuth 2.0. | [Instalação e uso](https://github.com/zackdartdev/heyshu) · [Versões](https://github.com/zackdartdev/heyshu/releases) |
| **FFive Hub** · Next.js, TypeScript | Uma sessão válida dá acesso a quais áreas? O servidor verifica o perfil. No módulo jurídico, o conector MCP só permite leitura. | [Módulos e acesso](https://github.com/zackdartdev/ffive-hub) |
| **PulseTV** · JavaScript, Java, PostgreSQL | Como atender um player que pula para o meio de um vídeo? O proxy valida a solicitação e lê trechos do conteúdo. No Android, o app incorpora um servidor HTTP/JSON. | [Distribuição por plataforma](https://github.com/zackdartdev/pulsetv) |
| **Zenith** · Kotlin, OkHttp | Como manter a leitura quando o serviço de tradução demora ou fica indisponível? Combinei envio multipart, consultas periódicas, cache e tradução local. | Código privado |

### Pelo terminal

Para ver o que foi distribuído na última versão do Shu Island, use a [GitHub CLI](https://cli.github.com/) autenticada.

```sh
# Mostra a versão e os nomes dos arquivos sem baixar o instalador
gh release view -R zackdartdev/heyshu --json tagName,assets --jq '.tagName, .assets[].name'
```

## Tecnologias que uso

| Área | Ferramentas e práticas |
| --- | --- |
| Linguagens | JavaScript, TypeScript, Java, Kotlin, Python, SQL, PL/pgSQL e C# |
| Aplicações | Node.js, Express, Next.js, React, Electron, Android e OkHttp |
| Integração | HTTP/HTTPS, REST, JSON, WebSocket, APIs assíncronas, OAuth 2.0, MCP por stdio e Streamable HTTP |
| Segurança e privacidade | HMAC-SHA256, scrypt, AES-256-GCM, controle de acesso por perfil, rate limiting e práticas de proteção de dados orientadas pela LGPD |
| IA e automação | Ollama, llama.cpp, Qwen, Whisper, APIs compatíveis com OpenAI, agentes, RAG, saída estruturada e n8n |
| Dados e BI | PostgreSQL, Supabase, Firebase, Firestore, Excel, Power Query, Power BI e Looker Studio |
| Sistemas de gestão | Protheus, Senior, Tasy, 4medic e ERPNext. Conhecimento conceitual de SAP e painel de monitoramento de integrações OData/BAPI no FFive Hub |
| Entrega e sustentação | Git, GitHub Actions, Vercel, diagnóstico de falhas e documentação de procedimentos no Notion |

## Do processo ao código

Na SkyVision, cuidei da infraestrutura de TI, de sites e de automações. Atendi mais de 30 empresas em seis países e participei da elaboração e defesa de um orçamento de R$ 75 mil. Hoje, na ZackLab, começo pelo fluxo de trabalho de quem vai usar o sistema. Mapeio as regras de negócio, defino os indicadores com a equipe e organizo as entregas com Lean e Kanban.

Tecnólogo em Análise e Desenvolvimento de Sistemas pelo IBMR. Português nativo e inglês C2.

<details>
<summary>Atividade no GitHub</summary>

![Estatísticas do perfil](profile/stats.svg)
![Histórico de contribuições](profile/heatmap.svg)

</details>

![Obrigado pela visita](profile/footer.svg)
