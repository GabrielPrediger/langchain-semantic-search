from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak

OUTPUT = "document.pdf"

def build():
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4,
                            leftMargin=2.5*cm, rightMargin=2.5*cm,
                            topMargin=2.5*cm, bottomMargin=2.5*cm)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle("Title2", parent=styles["Title"],
                                 fontSize=22, textColor=colors.HexColor("#1a237e"), spaceAfter=6)
    h1 = ParagraphStyle("H1", parent=styles["Heading1"],
                        fontSize=14, textColor=colors.HexColor("#1a237e"), spaceBefore=14, spaceAfter=4)
    h2 = ParagraphStyle("H2", parent=styles["Heading2"],
                        fontSize=12, textColor=colors.HexColor("#283593"), spaceBefore=10, spaceAfter=4)
    body = ParagraphStyle("Body2", parent=styles["Normal"], fontSize=10, leading=15, spaceAfter=6)
    caption = ParagraphStyle("Caption", parent=styles["Normal"],
                             fontSize=9, textColor=colors.grey, spaceAfter=4)

    story = []

    # --- Capa / Cabeçalho ---
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("SuperTechIABrazil", title_style))
    story.append(Paragraph("Relatório Corporativo Anual — 2023", styles["Heading2"]))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#1a237e")))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("Confidencial | Uso Interno e Externo Autorizado", caption))
    story.append(Spacer(1, 0.8*cm))

    # --- Sobre a Empresa ---
    story.append(Paragraph("1. Sobre a Empresa", h1))
    story.append(Paragraph(
        "A <b>SuperTechIABrazil</b> é uma empresa brasileira de tecnologia fundada em <b>2018</b>, "
        "com sede em <b>São Paulo, SP</b>. Especializada em soluções de Inteligência Artificial, "
        "a empresa tem como missão <i>democratizar o acesso à inteligência artificial para empresas brasileiras</i>, "
        "tornando tecnologias avançadas acessíveis a negócios de todos os portes.",
        body))
    story.append(Paragraph(
        "Sob a liderança do CEO <b>Carlos Mendes</b>, a SuperTechIABrazil cresceu de uma startup de 5 pessoas "
        "para uma empresa com <b>150 funcionários</b> em apenas cinco anos, consolidando-se como referência "
        "no mercado nacional de IA aplicada ao setor corporativo.",
        body))

    # --- Dados Financeiros ---
    story.append(Paragraph("2. Desempenho Financeiro 2023", h1))
    story.append(Paragraph(
        "O ano de 2023 representou um marco histórico para a SuperTechIABrazil. "
        "A empresa registrou crescimento de 42% em relação ao exercício anterior, "
        "impulsionado pela expansão da base de clientes e pelo lançamento de novos produtos.",
        body))

    financial_data = [
        ["Indicador", "Valor"],
        ["Faturamento total", "R$ 10.000.000,00"],
        ["Lucro liquido", "R$ 2.500.000,00"],
        ["Investimento em P&D", "R$ 1.200.000,00"],
        ["Margem de lucro liquido", "25%"],
        ["Crescimento vs 2022", "42%"],
    ]
    t = Table(financial_data, colWidths=[9*cm, 7*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a237e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#e8eaf6"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9fa8da")),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph(
        "O faturamento de R$ 10 milhões de reais em 2023 posicionou a empresa entre as 50 maiores "
        "empresas de tecnologia emergente do Brasil, segundo o ranking da Associação Brasileira de "
        "Startups (ABS).",
        body))

    # --- Produtos e Soluções ---
    story.append(Paragraph("3. Produtos e Soluções", h1))

    story.append(Paragraph("3.1 Plataforma de IA para Análise de Dados", h2))
    story.append(Paragraph(
        "Nossa plataforma proprietária processa grandes volumes de dados estruturados e não estruturados, "
        "gerando insights em tempo real por meio de modelos de machine learning. Utilizada por empresas "
        "dos setores financeiro, varejo e logística, a plataforma reduz em média 35% o tempo de tomada "
        "de decisão dos executivos.",
        body))

    story.append(Paragraph("3.2 Chatbots Corporativos", h2))
    story.append(Paragraph(
        "Desenvolvemos chatbots com processamento de linguagem natural (PLN) para atendimento ao cliente, "
        "suporte interno de RH e vendas automatizadas. Nossos bots estão ativos em canais como WhatsApp, "
        "Telegram, Webchat e Microsoft Teams, com taxa de resolução de 78% sem intervenção humana.",
        body))

    story.append(Paragraph("3.3 Automacao de Processos (RPA + IA)", h2))
    story.append(Paragraph(
        "Combinamos Robotic Process Automation (RPA) com modelos de IA para automatizar fluxos de trabalho "
        "repetitivos. Clientes relatam redução de até 60% nos custos operacionais após a implementação "
        "da solução, com retorno sobre investimento (ROI) médio de 8 meses.",
        body))

    story.append(PageBreak())

    # --- Clientes ---
    story.append(Paragraph("4. Base de Clientes", h1))
    story.append(Paragraph(
        "Ao final de 2023, a SuperTechIABrazil atendia <b>80 empresas no Brasil</b>, distribuídas "
        "nos seguintes segmentos:",
        body))

    clients_data = [
        ["Segmento", "Qtd. de Clientes", "% da Receita"],
        ["Financeiro e Seguros", "22", "31%"],
        ["Varejo e E-commerce", "18", "24%"],
        ["Saude e Farma", "14", "18%"],
        ["Logistica e Transporte", "12", "15%"],
        ["Outros", "14", "12%"],
        ["Total", "80", "100%"],
    ]
    ct = Table(clients_data, colWidths=[8*cm, 5*cm, 4*cm])
    ct.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#283593")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#c5cae9")),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.HexColor("#e8eaf6"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9fa8da")),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(ct)
    story.append(Spacer(1, 0.4*cm))

    # --- Pessoas ---
    story.append(Paragraph("5. Pessoas e Cultura", h1))
    story.append(Paragraph(
        "Com <b>150 funcionários</b>, a SuperTechIABrazil valoriza a diversidade e a inovação contínua. "
        "O time é composto por engenheiros de software, cientistas de dados, especialistas em IA, "
        "designers de produto e profissionais de negócios. A empresa investe em programas de capacitação "
        "interna e oferece bolsas de estudo para certificações em cloud e IA.",
        body))
    story.append(Paragraph(
        "O indice de satisfacao dos funcionarios (eNPS) atingiu 72 pontos em 2023, "
        "acima da media do setor de tecnologia no Brasil (58 pontos).",
        body))

    # --- P&D ---
    story.append(Paragraph("6. Pesquisa e Desenvolvimento", h1))
    story.append(Paragraph(
        "Em 2023, a SuperTechIABrazil investiu <b>R$ 1,2 milhao de reais</b> em P&D, "
        "representando 12% do faturamento total. Os principais projetos incluem modelos de linguagem "
        "customizados para o portugues brasileiro, integracao com LLMs open-source e desenvolvimento "
        "de um modulo de IA explicavel (XAI) para o setor financeiro.",
        body))

    # --- Expansão ---
    story.append(Paragraph("7. Perspectivas e Expansao 2024", h1))
    story.append(Paragraph(
        "Para 2024, a empresa planeja a <b>expansao internacional para Argentina e Chile</b>, "
        "mercados com alto potencial de adocao de solucoes de IA corporativa na America Latina. "
        "A estrategia de entrada inclui parcerias com consultorias locais e a adaptacao dos produtos "
        "para o espanhol latino-americano.",
        body))
    story.append(Paragraph(
        "A meta de faturamento para 2024 e de R$ 15 milhoes, representando crescimento de 50% "
        "sobre 2023. O numero de funcionarios deve chegar a 220 com a abertura de escritorios em "
        "Buenos Aires e Santiago.",
        body))

    # --- Missão ---
    story.append(Paragraph("8. Missao, Visao e Valores", h1))
    mv_data = [
        ["Missao", "Democratizar o acesso a inteligencia artificial para empresas brasileiras."],
        ["Visao", "Ser a principal empresa de IA corporativa da America Latina ate 2027."],
        ["Valores", "Inovacao, Etica, Transparencia, Impacto Social e Colaboracao."],
    ]
    mvt = Table(mv_data, colWidths=[4*cm, 12*cm])
    mvt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#e8eaf6")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9fa8da")),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("PADDING", (0, 0), (-1, -1), 10),
        ("LEADING", (1, 0), (1, -1), 15),
    ]))
    story.append(mvt)
    story.append(Spacer(1, 1*cm))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#9fa8da")))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "SuperTechIABrazil — Sao Paulo, SP | contato@supertechbrazil.com.br | www.supertechbrazil.com.br",
        caption))

    doc.build(story)
    print(f"PDF gerado: {OUTPUT}")

if __name__ == "__main__":
    build()
