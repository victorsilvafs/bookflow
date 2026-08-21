from database import conectar


def mostrar_resumo():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM livros")
    total_livros = cursor.fetchone()[0]

    cursor.execute("SELECT COALESCE(SUM(quantidade), 0) FROM livros")
    total_estoque = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usuarios")
    total_leitores = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM emprestimos
        WHERE data_devolucao IS NULL
    """)
    emprestimos_ativos = cursor.fetchone()[0]

    conexao.close()

    print("\n" + "=" * 45)
    print("             📊 RESUMO")
    print("=" * 45)
    print(f"📚 Livros cadastrados: {total_livros}")
    print(f"📦 Livros disponíveis: {total_estoque}")
    print(f"👤 Leitores cadastrados: {total_leitores}")
    print(f"🔄 Empréstimos ativos: {emprestimos_ativos}")
    print("=" * 45)


def livros_mais_emprestados():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            livros.titulo,
            COUNT(emprestimos.id) AS total_emprestimos
        FROM livros
        LEFT JOIN emprestimos
            ON livros.id = emprestimos.livro_id
        GROUP BY livros.id
        ORDER BY total_emprestimos DESC
        LIMIT 5
    """)

    livros = cursor.fetchall()

    conexao.close()

    print("\n" + "=" * 45)
    print("        🏆 LIVROS MAIS EMPRESTADOS")
    print("=" * 45)

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for posicao, livro in enumerate(livros, start=1):
        titulo, total = livro

        print(f"{posicao}. {titulo} — {total} empréstimo(s)")

    print("=" * 45)