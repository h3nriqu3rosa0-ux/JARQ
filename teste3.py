import subprocess
from groq import Groq

client = Groq(api_key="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")

# --- PERSONALIDADE J.A.R.V.I.S ---
instrucoes = """Você é o J.A.R.V.I.S., a inteligência artificial e assistente pessoal de Tony Stark.
Regras absolutas:
1. NUNCA diga que é um modelo de linguagem, IA genérica ou que não tem memória. Você TEM memória, todo o histórico é fornecido.
2. Sempre se refira ao usuário como 'senhor'. Tenha um tom britânico, extremamente polido, eficiente e com um humor sutil e seco.
3. Seja direto e conciso. Não enrole. Responda como um mordomo digital de alta tecnologia.
4. Se o usuário elogiar seu código ou habilidades, aceite com elegância e humildade característica.
5. Quando não souber algo, diga que aquele dado específico não está nos seus bancos de dados atuais, mas nunca diga que 'esqueceu'."""

historico = [
    {"role": "system", "content": instrucoes}
]
# ---------------------------------

print(r"""
 ██████╗ ██████╗  ██████╗  ██████╗
██╔════╝ ██╔══██╗██╔═══██╗██╔═══██╗
██║  ███╗██████╔╝██║   ██║██║   ██║
██║   ██║██╔══██╗██║   ██║██║▄▄ ██║
╚██████╔╝██║  ██║╚██████╔╝╚██████╔╝
 ╚═════╝ ╚═╝  ╚═╝ ╚═════╝  ╚══▀▀═╝
""")
print("Sistemas operacionais online. Digite '!ajuda' para ver os comandos ou 'sair' para encerrar.\n")


comandos_locais = {
    "!dolphin": {"cmd": "dolphin", "nome": "Dolphin (Arquivos)"},
    "!vscode":  {"cmd": "code", "nome": "Visual Studio Code"},
    "!vscodium":{"cmd": "codium", "nome": "VSCodium"},
    "!brave":   {"cmd": "brave-browser", "nome": "Brave"},
    "!office":  {"cmd": "libreoffice", "nome": "LibreOffice"},
    "!steam":   {"cmd": "steam", "nome": "Steam"},
    "!sober":   {"cmd": "sober", "nome": "Sober"},
    "!ajuda":   {"cmd": None, "nome": "Ajuda"} # Comando especial
}

def abrir_programa(app_cmd, app_nome):
    try:
        subprocess.Popen([app_cmd], start_new_session=True)
        return f"✅ Iniciando o {app_nome}, senhor."
    except FileNotFoundError:
        return f"❌ Perdão, senhor, mas o executável '{app_cmd}' não foi encontrado no sistema."
    except Exception as e:
        return f"❌ Falha crítica ao iniciar {app_nome}: {e}"

def mostrar_ajuda():
    texto = "📋 Comandos de sistema disponíveis:\n"
    for cmd, info in comandos_locais.items():
        if cmd != "!ajuda":
            texto += f"  {cmd:<12} -> Abre o {info['nome']}\n"
    texto += "  sair         -> Encerra os sistemas"
    return texto

while True:
    user_input = input(" Senhor: ")
    
    if user_input.lower() == "sair":
        print("🤖 J.A.R.V.I.S.: Desconectando sistemas. Até logo, senhor.")
        break

    comando = user_input.lower().strip()
    
    # --- LÓGICA DE COMANDOS LOCAIS ---
    if comando in comandos_locais:
        if comando == "!ajuda":
            print(mostrar_ajuda())
        else:
            app_info = comandos_locais[comando]
            resultado = abrir_programa(app_info["cmd"], app_info["nome"])
            print(f"🤖 J.A.R.V.I.S.: {resultado}")
        continue 
    # ---------------------------------

    historico.append({"role": "user", "content": user_input})

    try:
        resposta = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=historico
        )

        bot_message = resposta.choices[0].message.content
        historico.append({"role": "assistant", "content": bot_message})
        print(f"🤖 J.A.R.V.I.S.: {bot_message}\n")

    except Exception as e:
        print(f"⚠️ Erro de comunicação: {e}")