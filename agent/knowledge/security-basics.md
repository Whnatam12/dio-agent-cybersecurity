# Fundamentos de Segurança da Informação

## Conceitos Essenciais

- **Vulnerabilidade:** fraqueza técnica, de configuração ou de processo que pode ser explorada (ex.: consulta SQL montada por concatenação de string, serviço exposto sem autenticação).
- **Ameaça:** agente, evento ou circunstância com potencial de causar dano explorando uma vulnerabilidade (ex.: atacante externo, malware, erro operacional).
- **Risco:** combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** resultante para o negócio ou ambiente.

## Tríade CID

- **Confidencialidade:** garantir que informações sejam acessadas apenas por pessoas ou sistemas autorizados (ex.: criptografia, controle de acesso, menor privilégio).
- **Integridade:** assegurar que dados e sistemas não sejam alterados de forma indevida ou não autorizada (ex.: validação de entrada, consultas parametrizadas, hashes).
- **Disponibilidade:** manter sistemas e dados acessíveis quando necessários (ex.: backups, redundância, limitação de taxa / firewall).

## Boas Práticas Defensivas

1. **Menor privilégio:** conceder apenas as permissões estritamente necessárias.
2. **Defesa em profundidade:** combinar múltiplas camadas (rede, sistema operacional, aplicação, monitoramento).
3. **Entrada nunca é confiável:** validar, sanitizar e parametrizar toda entrada de usuário.
4. **Hardening contínuo:** desativar serviços desnecessários, manter patches atualizados e remover credenciais padrão.
5. **Logs e monitoramento:** registrar eventos críticos para detecção e resposta a incidentes (SIEM / EDR).
6. **Classificação de risco consistente:** sempre analisar **Impacto**, **Probabilidade** e **Severidade** para priorizar correções.
