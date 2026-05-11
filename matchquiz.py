"""
💘 MatchQuiz — Descubra seu perfil amoroso
Baseado no modelo DISC: Dominante, Influente, Estável, Conformado
"""

import os
import time
import sys


# ─── Cores ANSI ───────────────────────────────────────────────────────────────

class Cor:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"

    ROSA    = "\033[38;5;212m"
    CORAL   = "\033[38;5;209m"
    VERDE   = "\033[38;5;85m"
    ROXO    = "\033[38;5;135m"
    AMARELO = "\033[38;5;220m"
    CINZA   = "\033[38;5;245m"
    BRANCO  = "\033[97m"

    BG_ROSA   = "\033[48;5;218m"
    BG_CORAL  = "\033[48;5;215m"
    BG_VERDE  = "\033[48;5;85m"
    BG_ROXO   = "\033[48;5;135m"


def c(texto, *estilos):
    return "".join(estilos) + texto + Cor.RESET


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def digitar(texto, delay=0.018):
    """Imprime texto com efeito de digitação."""
    for ch in texto:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


# ─── Dados ────────────────────────────────────────────────────────────────────

PERGUNTAS = [
    {
        "categoria": "✈️  Viagens",
        "texto": "Férias chegando! Você prefere…",
        "opcoes": [
            {"emoji": "🏖️", "label": "Praia e sol",          "sub": "relaxar e curtir o mar",         "scores": {"D":1,"I":3,"S":2,"C":0}},
            {"emoji": "🏔️", "label": "Aventura na natureza", "sub": "trilha, camping, adrenalina",     "scores": {"D":3,"I":1,"S":2,"C":1}},
            {"emoji": "🏙️", "label": "Cidade cultural",      "sub": "museus, gastronomia, arquitetura","scores": {"D":1,"I":2,"S":1,"C":3}},
            {"emoji": "🏡", "label": "Ficar em casa",         "sub": "séries, conforto e paz",          "scores": {"D":0,"I":1,"S":3,"C":2}},
        ],
    },
    {
        "categoria": "🎵  Música",
        "texto": "Qual rolê musical é o seu?",
        "opcoes": [
            {"emoji": "🎸", "label": "Show ao vivo",          "sub": "energia total, multidão",         "scores": {"D":2,"I":3,"S":1,"C":0}},
            {"emoji": "🎧", "label": "Fone no mudo",           "sub": "playlist só pra mim",             "scores": {"D":1,"I":0,"S":2,"C":3}},
            {"emoji": "🎤", "label": "Karaokê com amigos",     "sub": "diversão garantida!",             "scores": {"D":1,"I":3,"S":2,"C":0}},
            {"emoji": "🎵", "label": "Tocando instrumento",    "sub": "criar e sentir a música",         "scores": {"D":2,"I":1,"S":1,"C":3}},
        ],
    },
    {
        "categoria": "🍕  Comida",
        "texto": "Sexta à noite — o que rola no jantar?",
        "opcoes": [
            {"emoji": "🍕", "label": "Pizza na caixinha",      "sub": "simples e delicioso",             "scores": {"D":1,"I":2,"S":3,"C":1}},
            {"emoji": "🍣", "label": "Restaurante novo",       "sub": "sempre explorando",               "scores": {"D":2,"I":3,"S":0,"C":1}},
            {"emoji": "👨‍🍳","label": "Cozinhar em casa",       "sub": "temperar com amor",               "scores": {"D":0,"I":1,"S":3,"C":2}},
            {"emoji": "🌮", "label": "Food truck na rua",      "sub": "o ambiente é tudo",               "scores": {"D":2,"I":3,"S":1,"C":0}},
        ],
    },
    {
        "categoria": "💬  Relacionamentos",
        "texto": "Numa discussão com o par, você…",
        "opcoes": [
            {"emoji": "🗣️", "label": "Fala tudo na hora",     "sub": "direto e sem rodeios",            "scores": {"D":3,"I":1,"S":0,"C":1}},
            {"emoji": "💬", "label": "Conversa com calma",    "sub": "ouve e pesa as palavras",          "scores": {"D":0,"I":1,"S":3,"C":2}},
            {"emoji": "🚶", "label": "Dá um tempo",            "sub": "precisa arejar a cabeça",         "scores": {"D":1,"I":0,"S":2,"C":3}},
            {"emoji": "😄", "label": "Usa o bom humor",        "sub": "ri pra aliviar a tensão",         "scores": {"D":0,"I":3,"S":2,"C":1}},
        ],
    },
    {
        "categoria": "☀️  Estilo de vida",
        "texto": "Seu sábado perfeito começa…",
        "opcoes": [
            {"emoji": "🏋️", "label": "Malhando cedo",         "sub": "disciplina em primeiro lugar",    "scores": {"D":3,"I":1,"S":1,"C":1}},
            {"emoji": "😴", "label": "Dormindo até tarde",     "sub": "merecido descanso",               "scores": {"D":0,"I":1,"S":3,"C":2}},
            {"emoji": "☕", "label": "Café lento com livro",   "sub": "curtindo o silêncio",             "scores": {"D":0,"I":0,"S":2,"C":3}},
            {"emoji": "🎉", "label": "Ligando pra galera",     "sub": "quem tá afim de sair?",           "scores": {"D":1,"I":3,"S":2,"C":0}},
        ],
    },
    {
        "categoria": "🐾  Animais",
        "texto": "Na sua casa, qual pet encaixa mais?",
        "opcoes": [
            {"emoji": "🐶", "label": "Cachorro",               "sub": "leal, animado, fiel",             "scores": {"D":2,"I":3,"S":2,"C":0}},
            {"emoji": "🐱", "label": "Gato",                   "sub": "independente e misterioso",       "scores": {"D":2,"I":0,"S":2,"C":3}},
            {"emoji": "🐠", "label": "Peixe",                  "sub": "zen, sem trabalho",               "scores": {"D":0,"I":1,"S":1,"C":3}},
            {"emoji": "🙅", "label": "Nenhum",                 "sub": "viver leve e livre",              "scores": {"D":1,"I":1,"S":0,"C":2}},
        ],
    },
    {
        "categoria": "💎  Valores",
        "texto": "O que mais importa pra você numa relação?",
        "opcoes": [
            {"emoji": "💪", "label": "Parceria e ambição",     "sub": "crescer juntos",                  "scores": {"D":3,"I":1,"S":1,"C":1}},
            {"emoji": "😊", "label": "Diversão e leveza",      "sub": "rir todo dia",                    "scores": {"D":0,"I":3,"S":2,"C":0}},
            {"emoji": "🤝", "label": "Lealdade total",         "sub": "confiar de olhos fechados",       "scores": {"D":1,"I":0,"S":3,"C":2}},
            {"emoji": "🧠", "label": "Conexão intelectual",    "sub": "papo que agrega",                 "scores": {"D":1,"I":1,"S":0,"C":3}},
        ],
    },
    {
        "categoria": "🎬  Filmes",
        "texto": "Qual sessão você escolhe hoje?",
        "opcoes": [
            {"emoji": "💥", "label": "Ação e aventura",        "sub": "cheio de energia",                "scores": {"D":3,"I":2,"S":0,"C":0}},
            {"emoji": "😂", "label": "Comédia romântica",      "sub": "leve e divertido",                "scores": {"D":0,"I":3,"S":2,"C":0}},
            {"emoji": "🎭", "label": "Drama intenso",          "sub": "que faça pensar",                 "scores": {"D":1,"I":1,"S":2,"C":3}},
            {"emoji": "👻", "label": "Terror ou suspense",     "sub": "adrenalina garantida",            "scores": {"D":2,"I":1,"S":0,"C":3}},
        ],
    },
    {
        "categoria": "📱  Tecnologia",
        "texto": "Qual é a sua relação com o celular?",
        "opcoes": [
            {"emoji": "📵", "label": "Uso o mínimo",           "sub": "prefiro a vida real",             "scores": {"D":1,"I":0,"S":3,"C":2}},
            {"emoji": "📸", "label": "Registro tudo",          "sub": "stories e memórias",              "scores": {"D":0,"I":3,"S":1,"C":1}},
            {"emoji": "🔔", "label": "Respondo rápido",        "sub": "sempre disponível",               "scores": {"D":2,"I":2,"S":2,"C":0}},
            {"emoji": "📚", "label": "Uso pra aprender",       "sub": "podcasts e notícias",             "scores": {"D":1,"I":0,"S":1,"C":3}},
        ],
    },
    {
        "categoria": "🚀  Planos",
        "texto": "Como você se enxerga daqui a 5 anos?",
        "opcoes": [
            {"emoji": "🚀", "label": "Liderando algo grande",  "sub": "construindo meu legado",          "scores": {"D":3,"I":2,"S":0,"C":1}},
            {"emoji": "🌍", "label": "Viajando o mundo",       "sub": "vivendo experiências",            "scores": {"D":1,"I":3,"S":1,"C":0}},
            {"emoji": "🏠", "label": "Casa e família",         "sub": "estabilidade e amor",             "scores": {"D":0,"I":1,"S":3,"C":2}},
            {"emoji": "🔬", "label": "Especialista na área",   "sub": "aprofundando conhecimento",       "scores": {"D":1,"I":0,"S":1,"C":3}},
        ],
    },
    {
        "categoria": "💭  Emoções",
        "texto": "Quando algo te incomoda, você…",
        "opcoes": [
            {"emoji": "🔥", "label": "Resolve na hora",        "sub": "não deixa acumular",              "scores": {"D":3,"I":1,"S":0,"C":1}},
            {"emoji": "😶", "label": "Guarda pra si",          "sub": "processa internamente",           "scores": {"D":0,"I":0,"S":2,"C":3}},
            {"emoji": "🫂", "label": "Fala com alguém próximo","sub": "precisa desabafar",               "scores": {"D":0,"I":2,"S":3,"C":1}},
            {"emoji": "✍️", "label": "Escreve ou cria",        "sub": "exprime de forma artística",      "scores": {"D":1,"I":2,"S":1,"C":3}},
        ],
    },
    {
        "categoria": "❤️  Amor",
        "texto": "Sua linguagem do amor favorita é…",
        "opcoes": [
            {"emoji": "🎁", "label": "Presentes e gestos",     "sub": "mostrar com ações",               "scores": {"D":2,"I":3,"S":1,"C":0}},
            {"emoji": "🤗", "label": "Toque físico",           "sub": "abraço e carinho",                "scores": {"D":1,"I":2,"S":3,"C":0}},
            {"emoji": "⏰", "label": "Tempo de qualidade",     "sub": "presença acima de tudo",          "scores": {"D":0,"I":1,"S":3,"C":2}},
            {"emoji": "💬", "label": "Palavras de afirmação",  "sub": "elogios e declarações",           "scores": {"D":1,"I":3,"S":1,"C":2}},
        ],
    },
]

PERFIS = {
    "D": {
        "nome":    "Dominante",
        "emoji":   "🔥",
        "cor":     Cor.CORAL,
        "titulo":  "DOMINANTE",
        "desc": (
            "Você sabe o que quer e vai atrás sem hesitar. "
            "Determinado(a), direto(a) e cheio(a) de energia. "
            "Na relação, você lidera com paixão e não tem medo de "
            "enfrentar qualquer desafio ao lado de quem ama."
        ),
        "ideal": (
            "Você combina com quem tem objetivos claros, aceita seu "
            "jeito direto de ser e não precisa de mão na cabeça. "
            "Perfis Estável e Influente equilibram bem o seu fogo! 🌿✨"
        ),
        "tracos": ["Decidido(a)", "Ambicioso(a)", "Intenso(a)", "Protetor(a)", "Corajoso(a)"],
        "compat": {"D": 55, "I": 80, "S": 85, "C": 60},
    },
    "I": {
        "nome":    "Influente",
        "emoji":   "✨",
        "cor":     Cor.ROSA,
        "titulo":  "INFLUENTE",
        "desc": (
            "Carismático(a), alegre e magnético(a). Você ilumina o "
            "ambiente e conecta pessoas com facilidade. Em relacionamentos, "
            "é apaixonado(a), espontâneo(a) e adora surpreender. "
            "Quer um amor que seja também seu melhor amigo(a)."
        ),
        "ideal": (
            "Você se dá bem com quem curte gente e diversão, mas que "
            "também te acalma nos momentos necessários. "
            "Perfis Estável e Dominante são combinações ótimas! 🌿🔥"
        ),
        "tracos": ["Comunicativo(a)", "Entusiasta", "Criativo(a)", "Carinhoso(a)", "Espontâneo(a)"],
        "compat": {"D": 80, "I": 65, "S": 90, "C": 55},
    },
    "S": {
        "nome":    "Estável",
        "emoji":   "🌿",
        "cor":     Cor.VERDE,
        "titulo":  "ESTÁVEL",
        "desc": (
            "Parceiro(a) de alma, leal e completamente confiável. "
            "Você valoriza a harmonia e cuida de quem ama com "
            "profundidade. Paciente e empático(a), você é o porto "
            "seguro da relação. Não gosta de conflito, mas não abre mão da verdade."
        ),
        "ideal": (
            "Você combina bem com quem valoriza conexão real e constância. "
            "Perfis Influente e Conformado respeitam seu ritmo "
            "e complementam seu coração! ✨🔭"
        ),
        "tracos": ["Leal", "Paciente", "Empático(a)", "Confiável", "Acolhedor(a)"],
        "compat": {"D": 75, "I": 90, "S": 70, "C": 85},
    },
    "C": {
        "nome":    "Conformado",
        "emoji":   "🔭",
        "cor":     Cor.ROXO,
        "titulo":  "CONFORMADO",
        "desc": (
            "Analítico(a), profundo(a) e perfeccionista com o coração. "
            "Você leva os relacionamentos a sério e busca qualidade em tudo. "
            "Detalhista e reflexivo(a), surpreende com sua sensibilidade "
            "quando se abre de verdade para alguém."
        ),
        "ideal": (
            "Você combina com quem respeita seu espaço e aprecia profundidade. "
            "Perfis Estável e Dominante complementam sua racionalidade "
            "com calor humano! 🌿🔥"
        ),
        "tracos": ["Detalhista", "Reflexivo(a)", "Íntegro(a)", "Profundo(a)", "Criterioso(a)"],
        "compat": {"D": 65, "I": 55, "S": 85, "C": 70},
    },
}


# ─── Utilitários de UI ────────────────────────────────────────────────────────

def barra_progresso(atual, total, largura=40):
    preenchido = int(largura * atual / total)
    barra = "█" * preenchido + "░" * (largura - preenchido)
    pct = int(100 * atual / total)
    return f"{c(barra, Cor.ROSA)}  {c(str(pct)+'%', Cor.CINZA)}"


def barra_compat(pct, largura=25):
    preenchido = int(largura * pct / 100)
    barra = "▓" * preenchido + "░" * (largura - preenchido)
    return barra


def linha(char="─", largura=56, cor=Cor.CINZA):
    return c(char * largura, cor)


def centralizar(texto, largura=56):
    return texto.center(largura)


def caixa(linhas, cor_borda=Cor.CINZA, largura=56):
    print(c("┌" + "─" * (largura - 2) + "┐", cor_borda))
    for l in linhas:
        # calcula len sem sequências ANSI
        limpo = ""
        skip = False
        for ch in l:
            if ch == "\033":
                skip = True
            if not skip:
                limpo += ch
            if skip and ch == "m":
                skip = False
        padding = largura - 2 - len(limpo)
        print(c("│", cor_borda) + l + " " * max(0, padding) + c("│", cor_borda))
    print(c("└" + "─" * (largura - 2) + "┘", cor_borda))


def quebrar_texto(texto, largura=52):
    palavras = texto.split()
    linhas, linha_atual = [], ""
    for p in palavras:
        if len(linha_atual) + len(p) + 1 <= largura:
            linha_atual += (" " if linha_atual else "") + p
        else:
            linhas.append(linha_atual)
            linha_atual = p
    if linha_atual:
        linhas.append(linha_atual)
    return linhas


# ─── Telas ────────────────────────────────────────────────────────────────────

def tela_boas_vindas():
    limpar()
    print()
    print(c("  💘  M A T C H Q U I Z", Cor.ROSA, Cor.BOLD))
    print(c("  Descubra seu perfil amoroso", Cor.CINZA))
    print()
    print(linha())
    print()
    print("  Você vai responder " + c("12 perguntas", Cor.ROSA, Cor.BOLD) + " sobre:")
    print()
    temas = [
        "✈️  Viagens e estilo de vida",
        "🎵  Música e entretenimento",
        "🍕  Comida e lazer",
        "❤️  Amor e relacionamentos",
    ]
    for t in temas:
        print(f"  {c('→', Cor.ROSA)}  {t}")
    print()
    print("  Ao final, você recebe seu perfil:")
    print(f"  {c('🔥 Dominante', Cor.CORAL)}  ·  "
          f"{c('✨ Influente', Cor.ROSA)}  ·  "
          f"{c('🌿 Estável', Cor.VERDE)}  ·  "
          f"{c('🔭 Conformado', Cor.ROXO)}")
    print()
    print(linha())
    print()
    nome = input(c("  Qual é o seu nome? ", Cor.BRANCO, Cor.BOLD)).strip()
    if not nome:
        nome = "Você"
    return nome


def tela_pergunta(idx, pergunta, resposta_anterior=None):
    limpar()
    total = len(PERGUNTAS)
    print()
    print(f"  {barra_progresso(idx, total)}")
    print(f"  {c(pergunta['categoria'], Cor.ROSA, Cor.BOLD)}   "
          f"{c(f'{idx+1}/{total}', Cor.CINZA)}")
    print()
    print(linha())
    print()
    print(f"  {c(pergunta['texto'], Cor.BRANCO, Cor.BOLD)}")
    print()

    opcoes = pergunta["opcoes"]
    for i, op in enumerate(opcoes, 1):
        numero = c(f"  [{i}]", Cor.ROSA, Cor.BOLD)
        emoji  = op["emoji"]
        label  = c(op["label"], Cor.BRANCO, Cor.BOLD)
        sub    = c(f"  {op['sub']}", Cor.CINZA)
        marcado = c("  ◀ selecionado", Cor.AMARELO) if resposta_anterior == i else ""
        print(f"{numero}  {emoji}  {label}{marcado}")
        print(f"          {sub}")
        print()

    print(linha())

    while True:
        try:
            raw = input(c(f"\n  Digite 1 a {len(opcoes)}: ", Cor.CINZA)).strip()
            if not raw:
                continue
            escolha = int(raw)
            if 1 <= escolha <= len(opcoes):
                return escolha
            print(c(f"  ⚠  Por favor, escolha entre 1 e {len(opcoes)}.", Cor.CORAL))
        except ValueError:
            print(c("  ⚠  Digite apenas o número da opção.", Cor.CORAL))


def tela_transicao(idx):
    msgs = [
        "Boa escolha! 🎯",
        "Interessante… 👀",
        "Isso diz muito sobre você! 💡",
        "Anotado! 📝",
        "Cada vez mais próximo(a) do seu perfil! 💘",
        "Ótimo! Continuando…",
    ]
    msg = msgs[idx % len(msgs)]
    print(f"\n  {c('✓', Cor.VERDE)}  {c(msg, Cor.CINZA)}")
    time.sleep(0.6)


def calcular_perfil(respostas):
    scores = {"D": 0, "I": 0, "S": 0, "C": 0}
    for qi, escolha in enumerate(respostas):
        op = PERGUNTAS[qi]["opcoes"][escolha - 1]
        for k, v in op["scores"].items():
            scores[k] += v
    top = max(scores, key=scores.get)
    return top, scores


def tela_calculando():
    limpar()
    print()
    print(c("  Calculando seu perfil…", Cor.ROSA, Cor.BOLD))
    print()
    passos = [
        "Analisando suas respostas",
        "Mapeando compatibilidades",
        "Identificando seu perfil amoroso",
        "Preparando seu resultado",
    ]
    for p in passos:
        print(f"  {c('▶', Cor.ROSA)}  {p}", end="", flush=True)
        for _ in range(3):
            time.sleep(0.3)
            print(".", end="", flush=True)
        print(f"  {c('✓', Cor.VERDE)}")
    time.sleep(0.5)


def tela_resultado(nome, top, scores):
    limpar()
    perfil = PERFIS[top]
    cor    = perfil["cor"]
    total  = sum(scores.values()) or 1

    print()
    # Cabeçalho
    print(c(f"  {'─'*52}", cor))
    print()
    print(c(f"  {perfil['emoji']}  {nome}, você é…", Cor.BRANCO, Cor.BOLD))
    print()
    print(c(f"  ✦  {perfil['titulo']}  ✦", cor, Cor.BOLD))
    print()
    print(c(f"  {'─'*52}", cor))

    # Descrição
    print()
    for l in quebrar_texto(perfil["desc"]):
        print(f"  {c(l, Cor.CINZA)}")

    # Traços
    print()
    print(c("  Suas características:", Cor.BRANCO, Cor.BOLD))
    tracos_str = "  " + "  ·  ".join([c(t, cor) for t in perfil["tracos"]])
    print(tracos_str)

    # Scores percentuais
    print()
    print(linha())
    print()
    print(c("  Seu mapa DISC", Cor.BRANCO, Cor.BOLD))
    print()
    for k, p in PERFIS.items():
        pct = int(scores[k] / total * 100)
        barra = barra_compat(pct, largura=20)
        destaque = c("  ◀ você", Cor.AMARELO) if k == top else ""
        print(f"  {p['emoji']}  {p['cor']}{p['nome']:<12}{Cor.RESET}  "
              f"{p['cor']}{barra}{Cor.RESET}  {c(str(pct)+'%', p['cor'])}{destaque}")
        print()

    # Compatibilidade com outros perfis
    print(linha())
    print()
    print(c("  Compatibilidade com outros perfis", Cor.BRANCO, Cor.BOLD))
    print()
    for k, pct in sorted(perfil["compat"].items(), key=lambda x: -x[1]):
        p = PERFIS[k]
        barra = barra_compat(pct, largura=22)
        print(f"  {p['emoji']}  {p['cor']}{p['nome']:<12}{Cor.RESET}  "
              f"{p['cor']}{barra}{Cor.RESET}  {c(str(pct)+'%', p['cor'])}")
        print()

    # Match ideal
    print(linha())
    print()
    print(c("  💘  Seu match ideal", Cor.ROSA, Cor.BOLD))
    print()
    for l in quebrar_texto(perfil["ideal"]):
        print(f"  {l}")

    print()
    print(linha())
    print()


def perguntar_novo_jogo():
    resp = input(c("  Jogar novamente? (s/n): ", Cor.CINZA)).strip().lower()
    return resp in ("s", "sim", "y", "yes", "1")


# ─── Loop principal ───────────────────────────────────────────────────────────

def main():
    while True:
        try:
            nome = tela_boas_vindas()

            respostas = []
            for idx, pergunta in enumerate(PERGUNTAS):
                anterior = respostas[idx] if idx < len(respostas) else None
                escolha  = tela_pergunta(idx, pergunta, resposta_anterior=anterior)

                if idx < len(respostas):
                    respostas[idx] = escolha
                else:
                    respostas.append(escolha)

                tela_transicao(idx)

            tela_calculando()
            top, scores = calcular_perfil(respostas)
            tela_resultado(nome, top, scores)

            if not perguntar_novo_jogo():
                print()
                digitar(c("  Até logo! Que o amor te encontre 💘\n", Cor.ROSA))
                break

        except KeyboardInterrupt:
            print(c("\n\n  Saindo… até mais! 👋\n", Cor.CINZA))
            sys.exit(0)


if __name__ == "__main__":
    main()
