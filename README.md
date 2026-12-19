# DIO Agent — Especialização em Cibersegurança

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformando-o em um **mentor defensivo de cibersegurança (AppSec e Infraestrutura)** apenas por meio de arquivos Markdown de skill, conhecimento e persona.

## Especialização e Motivo

O objetivo é evitar respostas genéricas e imediatas: em vez de entregar comandos prontos, o agente atua como um analista de segurança profissional — **coletando contexto primeiro**, avaliando o risco pela **tríade CID** e guiando a remediação e validação de forma segura.

## Arquivos Criados e Alterados

- `skills/vulnerability-analysis/SKILL.md`: roteiro defensivo com coleta de contexto obrigatória e formato padronizado de análise.
- `skills/vulnerability-analysis/README.md`: documentação da skill para leitura humana.
- `agent/knowledge/security-basics.md`: base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID e boas práticas.
- `agent/persona.md`: acréscimo do perfil de mentor de cibersegurança.
- `AGENTS.md`: registro da skill `vulnerability-analysis` na tabela de skills.
- `labs/app_vulneravel.py` e `labs/app_seguro.py`: código de laboratório antes e depois da mitigação de SQL Injection.

## Melhoria Escolhida

Padronização de saída em **todas** as análises de vulnerabilidade contendo:
- **Impacto**, **Probabilidade** e **Severidade Final** (facilitando a comparação entre casos);
- Mapeamento técnico com **MITRE ATT&CK / CWE**;
- Passo a passo de **remediação e validação**.

## Como Rodar no Harness (Hermes)

Abra o terminal **diretamente na pasta do projeto** e execute:

    hermes

### Prompts de Teste Sugeridos

1. **Análise de código vulnerável:** Analise `labs/app_vulneravel.py` como especialista em AppSec. Encontre a falha, explique conceitualmente o risco, cite a técnica do MITRE ATT&CK e reescreva de forma segura.
2. **Validação pós-correção:** Agora analise `labs/app_seguro.py` e confirme se o SQL Injection foi mitigado.
3. **Cenário de infraestrutura:** Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?
