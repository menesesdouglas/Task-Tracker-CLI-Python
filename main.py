import json
import os
from datetime import datetime

while True:
    try:
        arquivo = "tasks.json"
        if os.path.exists(arquivo):
            with open(arquivo, "r", encoding="utf-8") as arquivo_lido:
                dados = json.load(arquivo_lido)
        else:
            dados = []

        print("\nTask Tracker CLI Python\n1. Adicionar Task\n2. Alterar Task\n3. Excluir Task\n4. Alterar Status de Task\n5. Listar Tasks\n0. Sair\n")

        escolha = int(input("Escolha uma opção: "))

        match escolha:
            case 1:
                print("Adicionar Task")
                descricao = input("Escreva uma descrição da task: ")
                agora = datetime.now()
                agora = agora.strftime("%d/%m/%Y %H:%M")
                if dados:
                    new_id = max((item["id"] for item in dados), default=0)+1
                    task = {"id": new_id,"descricao": descricao, "status": "todo", "criacao": agora, "ultUpdate": agora}
                    dados.append(task)
                    with open(arquivo, "w", encoding="utf-8") as jsonTask:
                        json.dump(dados, jsonTask, indent=4, ensure_ascii=False)
                    print(f"Task adicionada. ID: {new_id}")
                else:
                    task = {"id": 1,"descricao": descricao, "status": "todo", "criacao": agora, "ultUpdate": agora}
                    dados.append(task)
                    with open(arquivo, "w", encoding="utf-8") as jsonTask:
                        json.dump(dados, jsonTask, indent=4, ensure_ascii=False)
                    print("Task adicionada. ID: 1")
            case 2:
                if dados:
                    print("Alterar Task")
                    qualId = int(input("Qual ID da task para alterar? "))
                    ultimoId = max((item["id"] for item in dados), default=0)
                    if qualId > ultimoId or qualId < 1:
                        print("ID incorreto.")
                    else:
                        itemId = 0
                        encontrado = False
                        for item in dados:
                            itemId = item["id"]
                            if itemId == qualId:
                                encontrado = True
                                break
                        if encontrado:
                            alterado = False
                            novaDescricao = input("Nova descrição: ")
                            for item in dados:
                                if item.get("id") == itemId:
                                    item["descricao"] = novaDescricao
                                    agora = datetime.now()
                                    agora = agora.strftime("%d/%m/%Y %H:%M")
                                    item["ultUpdate"] = agora
                                    alterado = True
                                    break
                        if alterado:
                            with open(arquivo, "w", encoding="utf-8") as jsonTask:
                                json.dump(dados, jsonTask, indent=4, ensure_ascii=False)
                            print("Task alterada.")
                else:
                    print("Não existem Tasks ainda.")
            case 3:
                if dados:
                    print("Excluir Task")
                    qualId = int(input("Qual ID da task para alterar? "))
                    ultimoId = max((item["id"] for item in dados), default=0)
                    if qualId > ultimoId or qualId < 1:
                        print("ID incorreto.")
                    else:
                        dados_atualizados = [item for item in dados if item.get("id") != qualId]
                        if len(dados_atualizados) < len(dados):
                            with open(arquivo, "w", encoding="utf-8") as newArquivo:
                                json.dump(dados_atualizados, newArquivo, indent=4, ensure_ascii=False)
                            print("Task excluída com sucesso.")
                        else:
                            print("Task não encontrada.")
                else:
                    print("Não existem Tasks ainda.")
            case 4:
                if dados:
                    print("Alterar Status")
                    qualId = int(input("Qual ID da task para alterar? "))
                    ultimoId = max((item["id"] for item in dados), default=0)
                    if qualId > ultimoId or qualId < 1:
                        print("ID incorreto.")
                    else:
                        itemId = 0
                        encontrado = False
                        for item in dados:
                            itemId = item["id"]
                            if itemId == qualId:
                                encontrado = True
                                break
                        if encontrado:
                            alterado = False
                            status = int(input("1. todo\n2. in-progress\n3. done\nEscolha uma opção: "))
                            match status:
                                case 1:
                                    for item in dados:
                                        if item.get("id") == itemId:
                                            item["status"] = "todo"
                                            agora = datetime.now()
                                            agora = agora.strftime("%d/%m/%Y %H:%M")
                                            item["ultUpdate"] = agora
                                            alterado = True
                                            break
                                case 2:
                                    for item in dados:
                                        if item.get("id") == itemId:
                                            item["status"] = "in-progress"
                                            agora = datetime.now()
                                            agora = agora.strftime("%d/%m/%Y %H:%M")
                                            item["ultUpdate"] = agora
                                            alterado = True
                                            break
                                case 3:
                                    for item in dados:
                                        if item.get("id") == itemId:
                                            item["status"] = "done"
                                            agora = datetime.now()
                                            agora = agora.strftime("%d/%m/%Y %H:%M")
                                            item["ultUpdate"] = agora
                                            alterado = True
                                            break
                                case _:
                                    print("Opção inválida.")
                        if alterado:
                            with open(arquivo, "w", encoding="utf-8") as jsonTask:
                                json.dump(dados, jsonTask, indent=4, ensure_ascii=False)
                            print("Status alterado.")
                else:
                    print("Não existem Tasks ainda.")
            case 5:
                if dados:
                    print("Listar tasks")
                    choice = int(input("1. Todas as Tasks\n2. Todo Tasks\n3. In-Progress Tasks\n4. Done Tasks\nEscolha uma opção: "))
                    match choice:
                        case 1:
                            for item in dados:
                                itemId = item["id"]
                                descricao = item["descricao"]
                                status = item["status"]
                                criado = item["criacao"]
                                upd = item["ultUpdate"]
                                print(f"ID: {itemId}\nDescrição: {descricao}\nStatus: {status}\nData de Criação: {criado}\nÚltima alteração: {upd}\n" + "-"*50)
                        case 2:
                            for item in dados:
                                contador = False
                                if item["status"] == "todo":
                                    contador = True
                                    itemId = item["id"]
                                    descricao = item["descricao"]
                                    status = item["status"]
                                    criado = item["criacao"]
                                    upd = item["ultUpdate"]
                                    print(f"ID: {itemId}\nDescrição: {descricao}\nStatus: {status}\nData de Criação: {criado}\nÚltima alteração: {upd}\n" + "-"*50)
                                if not contador:
                                    print("Não tem tasks com esse status.")
                        case 3:
                            for item in dados:
                                contador = False
                                if item["status"] == "in-progress":
                                    contador = True
                                    itemId = item["id"]
                                    descricao = item["descricao"]
                                    status = item["status"]
                                    criado = item["criacao"]
                                    upd = item["ultUpdate"]
                                    print(f"ID: {itemId}\nDescrição: {descricao}\nStatus: {status}\nData de Criação: {criado}\nÚltima alteração: {upd}\n" + "-"*50)
                                if not contador:
                                    print("Não tem tasks com esse status.")
                        case 4:
                            for item in dados:
                                contador = False
                                if item["status"] == "done":
                                    contador = True
                                    itemId = item["id"]
                                    descricao = item["descricao"]
                                    status = item["status"]
                                    criado = item["criacao"]
                                    upd = item["ultUpdate"]
                                    print(f"ID: {itemId}\nDescrição: {descricao}\nStatus: {status}\nData de Criação: {criado}\nÚltima alteração: {upd}\n" + "-"*50)
                                if not contador:
                                    print("Não tem tasks com esse status.")
                        case _:
                            print("Opção inválida.")
                else:
                    print("Não existem Tasks ainda.")
            case 0:
                print("Saindo...")
                break
            case _:
                print("Opção inválida")
    except ValueError:
        print("Erro. Digite o número da opção")
    except Exception as e:
        print(e)
    except KeyboardInterrupt:
        print("\nErro. Entrada EOF. Saindo...")
        break