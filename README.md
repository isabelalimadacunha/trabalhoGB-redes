# Trabalho GB - Transmissão Digital

## Objetivo

Simular um sistema de comunicação digital completo, do texto em ASCII até a
mensagem recebida, e medir a taxa de erro de bit (BER) em função da SNR. São
comparados dois códigos de linha (NRZ e Manchester) e duas modulações (BPSK e
QPSK) em um canal com ruído AWGN.

## Ambiente

- macOS 15.2 em Apple Silicon (arm64)
- Python 3.13
- numpy e matplotlib

## Estrutura

| Arquivo | O que faz |
|---|---|
| `src/message.py` | Converte o texto em bits (8 por caractere) e os bits de volta em texto |
| `src/line_coding.py` | Codificação NRZ e Manchester e as decodificações |
| `src/modulation.py` | Modulação e demodulação BPSK e QPSK |
| `src/channel.py` | Soma ruído gaussiano (AWGN) ou ruído em rajada |
| `src/metrics.py` | Calcula a BER |
| `simulate.py` | Liga todas as etapas, mostra a mensagem recebida e gera o log e o gráfico |

## Como executar

### 1. Clonar o repositório

```
git clone https://github.com/isabelalimadacunha/trabalhoGB-redes.git
cd trabalhoGB-redes
```

### 2. Instalar as dependências

É preciso ter o Python 3 instalado. As bibliotecas ficam num ambiente virtual,
separadas do resto do sistema:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Rodar a simulação

Com o ambiente virtual ativo, na raiz do repositório:

```
python3 simulate.py
```

O programa pede a mensagem a transmitir e se a demonstração deve usar ruído em
rajada. Se nada for digitado, usa "Redes de Computadores" e apenas AWGN.

Primeiro a mensagem é transmitida em 0, 4 e 8 dB para cada combinação, mostrando
o texto que chegou. Depois a BER é medida de 0 a 10 dB com 1 milhão de bits
aleatórios por ponto, uma vez com AWGN e outra com ruído em rajada. A semente é
fixa, então os resultados são sempre os mesmos. A execução leva cerca de dois
minutos.

| Ruído | Log | Gráfico |
|---|---|---|
| AWGN | `results/logs/ber_awgn.csv` | `results/plots/ber_awgn.png` |
| Rajada | `results/logs/ber_burst.csv` | `results/plots/ber_burst.png` |

## Resultados

### Ruído AWGN

![BER x SNR com AWGN](results/plots/ber_awgn.png)

O QPSK erra mais que o BPSK na mesma SNR porque os pontos da constelação ficam
mais próximos. O Manchester erra menos que o NRZ porque usa dois símbolos por bit,
o que gasta o dobro de energia e de banda. NRZ com BPSK e Manchester com QPSK ficam
praticamente iguais, já que os dois transmitem um bit por símbolo.

Os pontos sem erro em 1 milhão de bits não aparecem no gráfico porque a escala é
logarítmica. Eles indicam uma BER menor que 10⁻⁶, e não zero.

### Ruído em rajada

O ruído em rajada soma ao AWGN pulsos fortes que atingem 20 símbolos seguidos. Uma
rajada começa em 0,1% dos símbolos, então cerca de 2% deles são atingidos.

![BER x SNR com rajada](results/plots/ber_burst.png)

As linhas tracejadas são os resultados com AWGN. Em SNR baixa as curvas quase não
mudam, porque o ruído de fundo domina. A partir de 6 dB a BER para de cair e fica
num piso: cerca de 3 × 10⁻³ no NRZ com BPSK e 1,6 × 10⁻³ no Manchester com BPSK.
As rajadas são mais fortes que o sinal, então aumentar a SNR não resolve os erros
que elas causam. Contra esse tipo de ruído é preciso codificação de correção de
erros.

## Vídeo

Execução completa com a mensagem "Redes de Computadores" e ruído em rajada na
demonstração, até a geração dos logs e dos gráficos: [`demo.mp4`](demo.mp4).
