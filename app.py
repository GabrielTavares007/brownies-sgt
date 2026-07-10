from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# Dados falsos (Mock) para o sargento ver o sistema preenchido
pedidos_simulados = [
    {"nome": "Recruta Silva (Nº 42)", "qtd": 2, "status": "Pago"},
    {"nome": "Soldado Melo", "qtd": 1, "status": "Fiado"},
    {"nome": "Recruta Lima (Nº 12)", "qtd": 3, "status": "Fiado"}
]

# 1. Rota do Recruta (Para fazer pedido)
@app.route('/')
def index():
    html_recruta = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Brownies do Sgt</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    </head>
    <body class="bg-gray-100 font-sans min-h-screen flex items-center justify-center p-4">
        <div class="bg-white p-6 rounded-2xl shadow-lg w-full max-w-md text-center">
            <h1 class="text-3xl font-bold text-amber-700 mb-2">🍫 Brownies do Sgt</h1>
            <p class="text-gray-500 mb-6">Garanta o bizu do seu dia seguinte!</p>
            
            <form onsubmit="alert('Pedido enviado com sucesso pro Sargento!'); return false;" class="space-y-4 text-left">
                <div>
                    <label class="block text-gray-700 font-medium mb-1">Nome Completo / Nº</label>
                    <input type="text" placeholder="Ex: Recruta Biel Nº 105" class="w-full border rounded-xl p-3 focus:outline-amber-600" required>
                </div>
                <div>
                    <label class="block text-gray-700 font-medium mb-1">Quantidade</label>
                    <input type="number" min="1" value="1" class="w-full border rounded-xl p-3 focus:outline-amber-600" required>
                </div>
                <p class="text-xs text-red-500 font-semibold text-center mt-2">⏰ Encomendas até as 18:00h</p>
                <button type="submit" class="w-full bg-amber-600 hover:bg-amber-700 text-white font-bold p-3 rounded-xl transition">
                    🚀 Encomendar para Amanhã
                </button>
            </form>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_recruta)

# 2. Rota do Sargento (Painel Admin + Simulação do Bot)
@app.route('/sgt')
def admin():
    html_sgt = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Painel do Sargento</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    </head>
    <body class="bg-slate-900 text-white font-sans min-h-screen p-4">
        <div class="max-w-md mx-auto space-y-6">
            <header class="text-center py-4">
                <h1 class="text-2xl font-bold text-amber-400">📊 Painel de Controle Administrativo</h1>
                <p class="text-slate-400 text-sm">Gerenciamento de Vendas & Bots</p>
            </header>

            <!-- Cards de Finanças -->
            <div class="grid grid-cols-2 gap-4">
                <div class="bg-slate-800 p-4 rounded-xl border border-emerald-500/30">
                    <p class="text-xs text-slate-400">💰 Caixa Atual</p>
                    <p class="text-xl font-bold text-emerald-400">R$ 350,00</p>
                </div>
                <div class="bg-slate-800 p-4 rounded-xl border border-rose-500/30">
                    <p class="text-xs text-slate-400">🛑 Total Fiado</p>
                    <p class="text-xl font-bold text-rose-400">R$ 180,00</p>
                </div>
            </div>

            <!-- Botões de Ação do Bot -->
            <div class="bg-slate-800 p-4 rounded-xl space-y-3">
                <h2 class="text-sm font-semibold text-amber-400">🤖 Testar Automações (Simulador)</h2>
                <button onclick="alert('🤖 BOT RELATÓRIO:\\n\\nSargento, encomendas encerradas! Total para amanhã: 45 brownies. Meta de produção batida!')" class="w-full bg-blue-600 hover:bg-blue-700 text-xs font-bold p-2 rounded-lg">
                    📊 Disparar Relatório Diário
                </button>
                <button onclick="alert('🤖 BOT COBRANÇA (Dia 1º):\\n\\nEnviando mensagem para Soldado Melo: Olá, Soldado Melo! Passando para lembrar do fechamento do mês. Seu saldo devedor nos Brownies do Sgt é de R$ 24,00. Chave Pix: [SgtPix]. Obrigado!')" class="w-full bg-rose-600 hover:bg-rose-700 text-xs font-bold p-2 rounded-lg">
                    💸 Disparar Cobrança do Fiado
                </button>
            </div>

            <!-- Lista de Pedidos -->
            <div class="bg-slate-800 p-4 rounded-xl">
                <h2 class="text-sm font-semibold text-slate-300 mb-3">📋 Pedidos e Vendas do Mês</h2>
                <div class="space-y-2">
                    <div class="flex justify-between items-center bg-slate-700/50 p-2 rounded-lg text-sm">
                        <span>Recruta Silva (Nº 42) - 2 un.</span>
                        <span class="text-emerald-400 font-bold text-xs bg-emerald-500/10 px-2 py-1 rounded">PAGO</span>
                    </div>
                    <div class="flex justify-between items-center bg-slate-700/50 p-2 rounded-lg text-sm">
                        <span>Soldado Melo - 1 un.</span>
                        <span class="text-rose-400 font-bold text-xs bg-rose-500/10 px-2 py-1 rounded">FIADO</span>
                    </div>
                    <div class="flex justify-between items-center bg-slate-700/50 p-2 rounded-lg text-sm">
                        <span>Recruta Lima (Nº 12) - 3 un.</span>
                        <span class="text-rose-400 font-bold text-xs bg-rose-500/10 px-2 py-1 rounded">FIADO</span>
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_sgt)

if __name__ == '__main__':
    app.run(debug=True)