import csv
import sqlite3
import datetime

# Conectando com o banco de dados SQLite
conexao = sqlite3.connect("radar-passagens.db")
cursor = conexao.cursor()

with conexao:
    with open("precos-ficticios.csv", 'r', encoding='utf-8') as precos:
        leitor = csv.reader(precos)

        # pular o cabeçalho do arquivo CSV
        next(leitor)

        datas = []
        origens = []
        destinos = []
        companhias = []
        numeros_voos = []
        precos = []

        # Coletando os dados do csv
        for linha in leitor:
            datas.append(linha[0].strip())
            origens.append(linha[1].strip())
            destinos.append(linha[2].strip())
            companhias.append(linha[3].strip())
            numeros_voos.append(linha[4].strip())
            precos.append(float(linha[5].strip()))

        # Inserindo rotas
        rotas_existentes = set()

        for origem, destino in zip(origens, destinos):
            rota = (origem, destino)

            # Verificando se rota já foi cadastrada, se sim não insere novamente
            if rota not in rotas_existentes:
                cursor.execute("""
                    INSERT OR IGNORE INTO rotas (origem, destino) 
                    VALUES (?, ?)
                """, (origem, destino))

                rotas_existentes.add(rota)

        # Inserindo voos
        voos_existentes = set()

        for data, origem, destino, companhia, numero_voo in zip(datas, origens, destinos, companhias, numeros_voos):
            # Capturando o id da rota correspondente
            cursor.execute("""
                SELECT idRota
                FROM rotas
                WHERE origem = ? AND destino = ?
            """, (origem, destino))

            id_rota = cursor.fetchone()[0]

            voo = (id_rota, data, companhia, numero_voo)

            # Verificar se voo já foi cadastrado
            if voo not in voos_existentes:
                cursor.execute("""
                    INSERT OR IGNORE INTO voos (
                        idRota,
                        data,
                        companhia,
                        numero_voo
                    )
                    VALUES (?, ?, ?, ?)
                """, (id_rota, data, companhia, numero_voo))

                voos_existentes.add(voo)

        #Inserindo preços
        data_coleta = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for data, origem, destino, companhia, numero_voo, preco in zip(datas, origens, destinos, companhias, numeros_voos, precos):
            # Recuperando id do voo
            cursor.execute("""
                SELECT v.idVoo
                FROM voos v
                INNER JOIN rotas r
                    ON v.idRota = r.idRota
                WHERE r.origem = ?
                AND r.destino = ?
                AND v.data = ?
                AND v.companhia = ?
                AND v.numero_voo = ?
            """, (origem, destino, data, companhia, numero_voo))

            id_voo = cursor.fetchone()[0]

            # Inserindo preço e recuperando o id do preço inserido
            cursor.execute("""
                INSERT INTO precos (preco, data_coleta)
                VALUES (?, ?)     
            """, (float(preco), data_coleta))

            id_preco = cursor.lastrowid

            # Relacionando preço com o voo
            cursor.execute("""
                INSERT INTO possui (idPreco, idVoo)
                VALUES (?, ?)
            """, (id_preco, id_voo))