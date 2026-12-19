# Estudo de malware com Python | Desafio DIO

Neste desafio da DIO, estudei dois tipos de malware em um projeto educacional com Python. A prática de **ransomware** ajudou a entender como a criptografia pode deixar arquivos indisponíveis. A de **keylogger** mostrou o risco de expor senhas e outras informações digitadas. Registrei também o que aprendi ao configurar o ambiente e como esses comportamentos se relacionam com medidas de defesa.

## Preparação do ambiente

Usei Python 3.14 no Windows, com PowerShell e VS Code. Durante a configuração, encontrei um erro de importação da biblioteca `cryptography`. A tentativa de instalá-la diretamente na instalação principal também falhou, pois esse Python era gerenciado pelo `uv`. Resolvi a instalação com um ambiente virtual (`.venv`) e aprendi a conferir qual interpretador o VS Code usa para reconhecer as bibliotecas de cada projeto.

## Ransomware simulado

Trabalhei com arquivos de teste e usei o Fernet, da biblioteca `cryptography`, na prática de criptografia e descriptografia. Organizei a criptografia e a recuperação em scripts separados. O exercício também incluiu uma chave de teste e um aviso fictício de resgate, que representa a tentativa de extorsão depois que os arquivos ficam indisponíveis.

Essa etapa me ajudou a entender a relação entre a chave e a recuperação dos dados. Em um incidente real, a indisponibilidade dos arquivos pode interromper atividades inteiras, e um backup recuperável pode reduzir esse impacto. [Guia #StopRansomware da CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)

## Keylogger simulado

Trabalhei com eventos de teclado em Python e com o registro local em um arquivo de texto. O exercício diferenciava caracteres comuns de teclas como Enter, Tab e Esc. Isso me ajudou a entender por que a captura de entrada pode expor informações sensíveis mesmo quando elas aparecem mascaradas na tela.

O material estudado também abordou a execução discreta e o risco de os dados capturados saírem do computador. Um registro local já representa um risco à privacidade, e uma transferência externa amplia a exposição dessas informações. [MITRE ATT&CK — Keylogging](https://attack.mitre.org/techniques/T1056/001/)

## Prevenção e detecção

- **Backups e recuperação** — Manter cópias offline e testar a restauração periodicamente ajuda a recuperar arquivos após um incidente. [Guia #StopRansomware da CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)
- **Atualizações e conscientização** — Manter o sistema e os aplicativos atualizados reduz a exposição a falhas conhecidas. Conferir a origem de links, anexos e instaladores ajuda a reduzir o risco de executar conteúdo malicioso. [Guia #StopRansomware da CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)
- **Proteção do computador e da rede** — Antivírus e ferramentas de monitoramento ajudam a investigar alterações incomuns em arquivos e processos que monitoram o teclado sem motivo aparente. O firewall ajuda a controlar conexões de saída. [Guia #StopRansomware da CISA](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf) · [MITRE ATT&CK — Detecção de keylogging](https://attack.mitre.org/detectionstrategies/DET0089/)
- **Isolamento no laboratório** — Para práticas desse tipo, uma máquina virtual separada, com arquivos fictícios e sem contas pessoais, ajuda a limitar o impacto de um teste. O `.venv` mantém as dependências do Python separadas. A máquina virtual fornece o isolamento do laboratório.

## Conclusão

Foi muito bom fazer esse desafio. Aprender na prática como funcionam ataques de ransomware e keylogger me ajudou a entender melhor o que acontece com os arquivos e com as informações que a gente digita. Agora me sinto mais preparado para me proteger, porque sei quais cuidados posso tomar no dia a dia, como manter backups, atualizar meus programas e ter mais atenção ao abrir links e arquivos.
